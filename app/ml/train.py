import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from app.database.db import load_booking_data
from app.core.config import MODEL_PATH, SCALER_PATH

def train_model():
    df = load_booking_data()

    X = df.drop(columns=["id","abandoned"])
    y = df["abandoned"]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = LogisticRegression()
    model.fit(X_scaled, y)

    joblib.dump(model, MODEL_PATH)
    joblib.dump(scaler, SCALER_PATH)

    print("✅ Model trained and saved")

if __name__ == "__main__":
    train_model()