import joblib
import pandas as pd

MODEL_PATH = "models/predict_flag_invoice.pkl"
SCALER_PATH = "models/scaler.pkl"

def load_model(model_path: str = MODEL_PATH, scaler_path: str = SCALER_PATH):
    """
    Load trained classifier model.
    """
    with open(model_path, "rb") as f:
        model = joblib.load(f)
    with open(scaler_path, "rb") as f:
        scaler = joblib.load(f)
    return model, scaler


def predict_invoice_flag(input_data):
    """
    Predict invoice flag for new vendor invoices.
    
    Parameters
    ----------
    input_data : dict
    
    Returns
    -------
    pd.DataFrame with predicted flag
    """    
    model,scaler  = load_model()
    cols = [
        "invoice_quantity",
        "invoice_dollars",
        "Freight",
        "total_item_quantity",
        "total_item_dollars"
    ]

    input_df = pd.DataFrame([input_data])

    # enforce correct column order
    input_df = input_df[cols]
    print("Model Input:")
    print(input_df)
    scaled_input = scaler.transform(input_df)
    prediction = model.predict(scaled_input)

    input_df["Predicted_Flag"] = prediction
    return input_df

if __name__ == "__main__":
    
    # Example inference run (local testing)
    sample_data = {'invoice_quantity': 50,
                 'invoice_dollars': 352.95,
                 'Freight': 1.73,
                 'total_item_quantity': 162,
                 'total_item_dollars': 2476}
    
    prediction = predict_invoice_flag(sample_data)
    print(prediction)