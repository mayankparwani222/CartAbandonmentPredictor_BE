from fastapi import APIRouter
from app.services.prediction_service import get_prediction_for_booking

router = APIRouter()

@router.get("/")
def home():
    return {"status": "API running"}

@router.get("/predict/{booking_id}")
def predict_booking(booking_id: int):
    return get_prediction_for_booking(booking_id)