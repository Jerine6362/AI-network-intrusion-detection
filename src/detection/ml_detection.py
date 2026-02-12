import joblib
import pandas as pd
import csv
import os
from datetime import datetime

bundle = joblib.load("models/trained_model.pkl")
model = bundle["model"]
scaler = bundle["scaler"]

LOG_FILE = "reports/logs/live_alerts.csv"
os.makedirs("reports/logs", exist_ok=True)

def predict_packet(features, src_ip="unknown", dst_ip="unknown"):

    try:
        df = pd.DataFrame([features])
        df_scaled = scaler.transform(df)

        prediction = model.predict(df_scaled)[0]
        label = "Intrusion" if prediction == 1 else "Normal"

    except Exception:
        # Temporary fallback if ML fails
        label = "Normal"

    print(f"Prediction: {label}")

    # ALWAYS LOG (important)
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            datetime.now(),
            src_ip,
            dst_ip,
            label
        ])
