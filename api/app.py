from fastapi import FastAPI
import sys, os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from predict import forecast

app = FastAPI()

@app.get("/forecast")
def get_forecast(steps: int = 5):
    result = forecast(steps)
    return {"forecast": result}
