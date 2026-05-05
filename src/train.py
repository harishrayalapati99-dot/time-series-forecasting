import pandas as pd
import joblib
from statsmodels.tsa.arima.model import ARIMA

from config import DATA_PATH, MODEL_PATH
from preprocessing import preprocess

df = pd.read_csv(DATA_PATH)
df = preprocess(df)

model = ARIMA(df['value'], order=(1,1,1))
model_fit = model.fit()

joblib.dump(model_fit, MODEL_PATH)
print("Model trained and saved")
