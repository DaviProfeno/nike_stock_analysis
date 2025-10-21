# src/forecasting.py
import matplotlib.pyplot as plt
import os
import numpy as np
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_squared_error, mean_absolute_error

def train_arima(ts, order=(5,1,0), test_size=90):
    train = ts.iloc[:-test_size]
    test = ts.iloc[-test_size:]
    
    model = ARIMA(train, order=order)
    model_fit = model.fit()
    forecast = model_fit.forecast(steps=test_size)
    
    mse = mean_squared_error(test, forecast)
    mae = mean_absolute_error(test, forecast)
    rmse = np.sqrt(mse)
    
    metrics = {"MSE": mse, "MAE": mae, "RMSE": rmse}
    return train, test, forecast, metrics

def plot_forecast(train, test, forecast, save_path="../reports/forecast_arima.png"):
    plt.figure(figsize=(12,5))
    plt.plot(train.index, train, label='Entrenamiento')
    plt.plot(test.index, test, label='Real')
    plt.plot(test.index, forecast, label='Predicción ARIMA', color='red')
    plt.fill_between(test.index, forecast, test, color='pink', alpha=0.3)
    plt.title('Predicción ARIMA del precio de cierre de Nike')
    plt.xlabel('Fecha')
    plt.ylabel('Precio de cierre ($)')
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.show()