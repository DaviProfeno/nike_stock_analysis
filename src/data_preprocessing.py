# src/data_preprocessing.py
import pandas as pd
import os

def load_data(filename="../data/Nike_historical_data.csv"):
    base_path = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(base_path, filename)
    df = pd.read_csv(file_path)
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date")
    return df

def add_daily_returns(df):
    df["Daily_Return"] = df["Close"].pct_change() * 100
    return df
