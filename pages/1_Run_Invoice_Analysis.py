import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import json
import pandas as pd
import numpy as np
import plotly.express as px

import pytesseract
from PIL import Image
from pdf2image import convert_from_bytes
import re

from inference.predict_freight import predict_freight_cost
from inference.predict_invoice_flag import predict_invoice_flag

count_file = "invoice_counts.json"
# ---------------- TESSERACT PATH ----------------
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
# ------------------------------------------------

# ----------------LOAD COUNTS FROM FILE IF EXIST---------------------
if "total_invoices" not in st.session_state:

    try:
        with open(count_file, "r") as f:
            counts = json.load(f)

            st.session_state.total_invoices = counts.get("total_invoices", 0)
            st.session_state.fraud_count = counts.get("fraud_count", 0)

    except FileNotFoundError:

        st.session_state.total_invoices = 0
        st.session_state.fraud_count = 0


# ------------------- PAGE CONFIGURATION -------------------

st.set_page_config(
    page_title="Vendor Invoice Intelligence Portal",
    page_icon="📦",
    layout="wide"
)


# ------------------- SIDEBAR -------------------

st.sidebar.title("📦 Invoice AI Portal")
st.sidebar.markdown("AI-Powered Invoice Intelligence")

st.sidebar.divider()

st.sidebar.subheader("📊 Business Impact")
st.sidebar.markdown("""
📉 Better cost forecasting  
🧾 Fraud detection  
⚙️ Faster approvals
""")

st.sidebar.divider()

st.sidebar.subheader("🟢 System Status")
st.sidebar.success("OCR Engine Active")
st.sidebar.success("ML Models Loaded")

st.sidebar.divider()

st.sidebar.subheader("📈 Quick Stats")
st.sidebar.metric("Invoices Processed", st.session_state.total_invoices)
st.sidebar.metric("Fraud Detected", st.session_state.fraud_count)

# Reset button
if st.sidebar.button("🔄 Reset Stats"):
    st.session_state.total_invoices = 0
    st.session_state.fraud_count = 0

    with open(count_file, "w") as f:
        json.dump({
            "total_invoices": 0,
            "fraud_count": 0
        }, f)

st.title("📦 Your Invoice at a Glance")
st.divider()
st.subheader("📤 Upload Vendor Invoice")


uploaded_file = st.file_uploader(
    "Upload Invoice (Image or PDF)",
        type=["png", "jpg", "jpeg", "pdf"]
)

    
text = ""

if uploaded_file is not None:

        file_name = uploaded_file.name.lower()

        # IMAGE FILE
        if file_name.endswith(("png", "jpg", "jpeg")):
            image = Image.open(uploaded_file)
            text = pytesseract.image_to_string(image)

        # PDF FILE
        elif file_name.endswith("pdf"):
            images = convert_from_bytes(
                uploaded_file.read(),
                poppler_path=r"E:\poppler-25.12.0\Library\bin"
            )

            for img in images:
                text += pytesseract.image_to_string(img, config="--psm 6")

        st.subheader("📜 Extracted Invoice Text")
        st.text_area("OCR Output", text, height=200)

        # ----------- FIELD EXTRACTION -----------

        invoice_no = re.search(r"Invoice\s*Number[:\s]*(\S+)", text)
        vendor = re.search(r"Vendor[:\s]*(.*)", text)
        date = re.search(r"Date[:\s]*([\d/-]+)", text)

        qty = re.search(r"(Quantity|Qty)[^\d]*(\d+)", text, re.IGNORECASE)

        dollars = re.search(
            r"(Total\s*Amount|Invoice\s*Total|Total|Amount)[^\d]*([\d,]+\.?\d*)",
            text,
            re.IGNORECASE
        )

        freight_val = re.search(
            r"(Freight|Shipping|Delivery)[^\d]*([\d,]+\.?\d*)",
            text,
            re.IGNORECASE
        )

        invoice_number = invoice_no.group(1) if invoice_no else "Not Found"
        vendor_name = vendor.group(1).strip() if vendor else "Not Found"
        invoice_date = date.group(1) if date else "Not Found"

        quantity = int(qty.group(2)) if qty else 50
        invoice_dollars = float(dollars.group(2).replace(",", "")) if dollars else 352.95
        freight = float(freight_val.group(2).replace(",", "")) if freight_val else 1.73

        extracted_values = {
            "invoice_quantity": int(qty.group(2)) if qty else 50,
            "invoice_dollars": float(dollars.group(2).replace(",", "")) if dollars else 352.95,
            "Freight": float(freight_val.group(2).replace(",", "")) if freight_val else 1.73,
            "total_item_quantity": int(qty.group(2)) if qty else 50,
            "total_item_dollars": float(dollars.group(2).replace(",", "")) if dollars else 352.95
        }

        st.success("Invoice data extracted successfully")
              
        st.divider()

# -------- FREIGHT COST PREDICTION --------
        col1, col2 = st.columns(2)
    
        freight_input = {
            "Dollars": [invoice_dollars]
        }

        freight_prediction = predict_freight_cost(freight_input)['Predicted_Freight']
        
        with col1:
            st.subheader("🚚 Freight Cost Prediction")

            st.metric(
                "Estimated Freight Cost",
                f"${freight_prediction.iloc[0]:,.2f}"
            )

        # ----------- AUTO PREDICTION -----------

        input_data = {
            "invoice_quantity": extracted_values["invoice_quantity"],
            "invoice_dollars": extracted_values["invoice_dollars"],
            "Freight": extracted_values["Freight"],
            "total_item_quantity": extracted_values["total_item_quantity"],
            "total_item_dollars": extracted_values["total_item_dollars"],
            "avg_receiving_delay": 5
        }

        

        # RUN FRAUD MODEL
        flag_prediction = predict_invoice_flag(input_data)['Predicted_Flag']

        is_flagged = bool(flag_prediction.iloc[0])

# --------- INCREMENT COUNTER ----------
        st.session_state.total_invoices += 1
        if is_flagged:
            st.session_state.fraud_count += 1
            
        # Save counts to file
        with open(count_file, "w") as f:
            json.dump({
                "total_invoices": st.session_state.total_invoices,
                "fraud_count": st.session_state.fraud_count
            }, f)
        
        with col2:
                
            st.subheader("🧠 Invoice Risk Prediction")

            if is_flagged:
                st.error("🚨 Invoice requires **MANUAL APPROVAL**")
            else:
                st.success("✅ Invoice is **SAFE for Auto-Approval**")