from app.ml.predictor import predict
from app.database.db import load_booking_data
from fastapi import HTTPException

def get_prediction_for_booking(booking_id: int):
    df = load_booking_data()
    df = df[df['id']==booking_id]
    if df is None or df.empty:
        raise HTTPException(status_code=404, detail="Booking not found")
    
    df = df.drop(columns=['id','abandoned'])

    # handle missing values
    df = df.fillna(0)
    
    features = df
    probability = predict(features)

    return {
        "booking_id": booking_id,
        "abandonment_probability": probability
    }