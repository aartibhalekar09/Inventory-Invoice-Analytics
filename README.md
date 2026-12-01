# Inventory Invoice Analytics

## Overview

Inventory Invoice Analytics is a machine learning project built to automate invoice analysis and help finance teams make faster, more informed decisions.

The system handles two main tasks:

- **Freight Cost Prediction** – estimates the expected freight cost for an invoice based on historical purchase data.
- **Invoice Risk Flagging** – predicts whether an invoice should be flagged for manual review, based on its characteristics.

It also uses OCR to pull invoice information directly from uploaded images or PDFs, so you don't have to enter data manually.

## Features

- Invoice OCR using Tesseract
- Support for PDF invoices
- Freight cost prediction (regression)
- Manual approval flagging (classification)
- Interactive dashboard built with Streamlit
- Plotly visualizations
- SQLite for data storage
- ML models built with scikit-learn

## Tech Stack

**Language:** Python 3.12
**Framework:** Streamlit
**ML:** scikit-learn
**Data handling:** Pandas, NumPy
**Visualization:** Plotly, Matplotlib
**OCR:** Tesseract OCR, pytesseract, pdf2image
**Database:** SQLite
**Other libraries:** Joblib, Pillow, python-dotenv, OpenPyXL

## Database

The SQLite database is not included in this repository due to its large size.
Users must obtain the project database separately to train the models or reproduce the original results.

## Project Structure


'''text
Inventory-Invoice-Analytics/
│
├── freight_cost_prediction/
│   ├── data_preprocessing.py
│   ├── modeling_evaluation.py
│   └── train.py
│
├── invoice_flagging/
│   ├── data_preprocessing.py
│   ├── modeling_evaluation.py
│   └── train.py
│
├── inference/
│   ├── extract_invoice_fields.py
│   ├── predict_freight.py
│   └── predict_invoice_flag.py
│
├── models/
│   ├── predict_flag_invoice.pkl
│   ├── predict_freight_model.pkl
│   └── scaler.pkl
│
├── notebooks/
│   ├── Invoice Flagging.ipynb
│   └── Predicting Freight Cost.ipynb
│
├── pages/
│   └── 1_Run_Invoice_Analysis.py
│
├── Home.py
├── invoice_counts.json
├── requirements.txt
├── README.md
└── .gitignore
'''


## Installation

**1. Clone the repo**

git clone <repository_url>
(or just download it as a ZIP)


**2. Move into the project folder**

cd Inventory-Invoice-Analytics


**3. Create a virtual environment**

py -3.12 -m venv venv


**4. Activate it**

Windows PowerShell:
.\venv\Scripts\Activate.ps1

Windows CMD:
venv\Scripts\activate


**5. Install dependencies**

pip install -r requirements.txt


## External Software You'll Need

**Tesseract OCR**

Grab it from https://github.com/UB-Mannheim/tesseract/wiki and install it. If needed, point the project to your install location:

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


**Poppler**

Download Poppler for Windows and extract it somewhere, e.g.:

E:\poppler\Library\bin

Then update the path in the code:
convert_from_bytes(pdf_bytes, poppler_path=r"E:\poppler\Library\bin")


## Running It

streamlit run Home.py

or

python -m streamlit run Home.py


## Models

**Regression (freight cost prediction)**
- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

Evaluated using MAE, RMSE, and R².

**Classification (invoice flagging)**
- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

Evaluated using accuracy, precision, recall, and F1 score.

## How It Works

1. Upload an invoice (image or PDF)
2. OCR extracts the relevant fields
3. Fields get processed and cleaned up
4. Freight cost gets predicted
5. Invoice risk gets classified
6. Results show up on the Streamlit dashboard

## Retraining the Models

python freight_cost_prediction/train.py
python invoice_flagging/train.py


Updated model files get saved automatically to the `models/` folder.

## Troubleshooting

**ModuleNotFoundError**
Install whatever's missing:

pip install <package_name>

or just reinstall everything:

pip install -r requirements.txt


**Streamlit not found**

pip install streamlit


**TesseractNotFoundError**
Check that Tesseract is actually installed:

tesseract --version

and make sure the path in the code matches your install.

**PDFInfoNotInstalledError**
Install Poppler and double check the path you've set in the code.

**Model compatibility error**

If you see something like:

ValueError: node array from the pickle has an incompatible dtype

just retrain the models — this usually happens after a scikit-learn version change:

python freight_cost_prediction/train.py
python invoice_flagging/train.py


## Author

**Aarti Bhalekar**
Master's in Data Science

## License

Built for academic and educational purposes.