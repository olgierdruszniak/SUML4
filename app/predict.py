import joblib
from pathlib import Path

model = joblib.load(Path(__file__).resolve().parents[1] / "model.joblib")

def predict(features):
    return int(model.predict([features])[0])