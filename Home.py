import streamlit as st

st.set_page_config(
    page_title="Vendor Invoice Intelligence Portal",
    page_icon="📦",
    layout="wide"
)

# ------------------- Title -------------------
st.title("📦 Vendor Invoice Intelligence Portal")

# ------------------- Intro Text -------------------
st.markdown("""
### AI-Powered Invoice Insights

Welcome to the **Vendor Invoice Intelligence Portal** – your smart assistant for faster, safer, and more accurate invoice processing.

What we do for you:

- 🚚 **Estimate Freight Costs** quickly and accurately  
- 🧾 **Identify Risky or Fraudulent Invoices** before approvals  
- ⚡ **Reduce Manual Work** and speed up finance operations  

Turn your invoice data into **actionable insights**, helping you make smarter decisions effortlessly.
""")

st.divider()

# ------------------- Benefit Cards -------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.info("### 🚚 Freight Prediction\nQuickly estimate shipping costs from invoice data.")

with col2:
    st.success("### 🧾 Invoice Risk\nDetect potentially fraudulent or unusual invoices instantly.")

with col3:
    st.warning("### ⚡ Time Saved\nReduce manual finance work and speed up approvals.")

st.divider()

# ------------------- Get Started Button -------------------
col_left, col_center, col_right = st.columns([1,2,1])
with col_center:
    if st.button("🚀 Get Started", use_container_width=True):
        st.switch_page("pages/1_Run_Invoice_Analysis.py")