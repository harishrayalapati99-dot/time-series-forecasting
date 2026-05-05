# Time Series Forecasting (Production)

## Features
- Time series preprocessing
- ARIMA model training
- Forecasting API (FastAPI)
- Modular structure

## Run

pip install -r requirements.txt
python src/train.py
uvicorn api.app:app --reload
