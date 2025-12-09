# app.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import pickle
import numpy as np
import os
import sys

# --- Model and Scaler Loading ---
model_path = "model.pkl"
scaler_path = "scaler.pkl"
importances_path = "importances.pkl"

ml_model = None
ml_scaler = None
feature_importances = None # New variable for importances

# Load files when the server starts
try:
    with open(model_path, 'rb') as f:
        ml_model = pickle.load(f)
    with open(scaler_path, 'rb') as f:
        ml_scaler = pickle.load(f)
    with open(importances_path, 'rb') as f:
        feature_importances = pickle.load(f) # Load feature data
    print("✅ ML Model, Scaler, and Importances loaded successfully.")
    MODEL_LOADED = True
except FileNotFoundError:
    print(f"❌ ERROR: Model file not found. Ensure you run 'python train.py' first to create {model_path}, {scaler_path}, and {importances_path}.")
    sys.exit(1)
except Exception as e:
    print(f"❌ ERROR loading ML files: {e}")
    sys.exit(1)

# ---------------- FASTAPI APP SETUP ----------------
app = FastAPI(title="Stress Detection API", version="1.0")

# Allow frontend connection (Streamlit / Vercel)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- INPUT MODEL ----------------
class StressInput(BaseModel):
    heart_rate: float
    sleep_hours: float
    snoring_rate: float
    body_temp: float

# ---------------- STRESS PREDICTION LOGIC (ML-BASED) ----------------
def predict_stress_ml(heart_rate, sleep_hours, snoring_rate, body_temp):
    """
    Predicts stress level using the loaded ML model and returns prediction 
    and feature importances.
    """
    # CRITICAL: Feature order MUST match the training order:
    # ["snoring", "bodytemperature", "sleepinghours", "heartrate"]
    raw_data = np.array([[snoring_rate, body_temp, sleep_hours, heart_rate]])

    # Scale the input data using the trained scaler
    data_scaled = ml_scaler.transform(raw_data)

    # Predict the stress level (output is an integer 0-5)
    stress_level_int = ml_model.predict(data_scaled)[0]
    stress_level_float = float(stress_level_int)

    # Category mapping based on the integer class prediction
    if stress_level_int <= 1:
        category = "Low"
        message = "You seem calm and relaxed. Keep maintaining good habits."
    elif stress_level_int <= 3:
        category = "Moderate"
        message = "You’re moderately stressed. Consider short breaks or meditation."
    else: # 4 and 5
        category = "High"
        message = "You’re experiencing high stress. Take rest and prioritize self-care."

    # Return prediction results PLUS feature importances
    return {
        "stress_level": stress_level_float,
        "category": category,
        "message": message,
        "feature_importances": feature_importances["importances"] # Pass the array
    }

# ---------------- PREDICT ENDPOINT ----------------
@app.post("/predict")
async def predict(data: StressInput):
    result = predict_stress_ml(
        data.heart_rate,
        data.sleep_hours,
        data.snoring_rate,
        data.body_temp
    )
    return result

# ---------------- ROOT ENDPOINT ----------------
@app.get("/")
def home():
    return {"message": "Stress Detection API is running (ML Model active)."}

# ---------------- RUN SERVER ----------------
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)