# train.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
import pickle
import numpy as np
import os

# --- Configuration ---
# NOTE: The order here is CRITICAL and must match the prediction order in app.py
FEATURE_COLUMNS = ["snoring", "bodytemperature", "sleepinghours", "heartrate"]
TARGET_COLUMN = "stresslevel"

# Load your dataset
try:
    df = pd.read_csv("stress_data.csv")
    print("✅ Dataset loaded successfully.")
except FileNotFoundError:
    print("❌ ERROR: 'stress_data.csv' not found. Please place it in the same directory.")
    # Exit if data is missing, as training cannot proceed.
    import sys
    sys.exit(1)


# Extract features and target
X = df[FEATURE_COLUMNS]
y = df[TARGET_COLUMN]

# Normalize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

# Train the model
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# --- Save Model Components ---

# 1. Save model
pickle.dump(model, open("model.pkl", "wb"))

# 2. Save scaler
pickle.dump(scaler, open("scaler.pkl", "wb"))

# 3. Save feature importances and their corresponding names for app.py
feature_data = {
    "features": FEATURE_COLUMNS,
    "importances": model.feature_importances_.tolist()
}
pickle.dump(feature_data, open("importances.pkl", "wb"))

print("\n✅ Training complete.")
print("Saved files: model.pkl, scaler.pkl, importances.pkl.")