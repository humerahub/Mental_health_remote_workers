from fastapi import APIRouter
from app.schema import EmployeeInput
from app.ml.inference import predict_employee

router = APIRouter()

@router.post("/predict")
def predict(input: EmployeeInput):
    input_dict = input.dict()  # convert Pydantic model to dict
    prediction = predict_employee(input_dict)
    return {"prediction": prediction}
