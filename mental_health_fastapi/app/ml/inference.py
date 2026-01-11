import joblib
import pandas as pd

ACTIVE_MODEL = "models/active/model_latest.pkl"

model = joblib.load(ACTIVE_MODEL)

def predict_employee(input_data: dict):
    """
    input_data: dictionary with keys same as EmployeeInput
    returns predicted class (Good/Moderate/Poor)
    """
    df = pd.DataFrame([input_data])  # Convert single input to DataFrame
    prediction = model.predict(df)
    return prediction[0]  # return single value
