import joblib
import pandas as pd
from config import MODEL_PATH

def forecast(steps=5):
    model = joblib.load(MODEL_PATH)
    forecast = model.forecast(steps=steps)
    return forecast.tolist()
