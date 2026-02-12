import joblib
import numpy as np
from app.core.config import MODEL_PATH, SCALER_PATH

model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

def predict(features):
    arr = np.array(features).reshape(1, -1)
    arr_scaled = scaler.transform(arr)
    prob = model.predict_proba(arr_scaled)[0][1]
    return float(prob)