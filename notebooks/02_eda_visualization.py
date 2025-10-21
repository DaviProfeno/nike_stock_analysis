# 02_eda_visualization.py
# Exploratory Data Analysis (EDA) - Nike Stock

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# --- Configuración ---
plt.style.use("seaborn-v0_8-whitegrid")
sns.set_palette("Set2")

# --- Ruta al CSV ---
base_path = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(base_path, "../data/Nike_historical_data.csv")

# --- Cargar datos ---
df = pd.read_csv(data_path)

# --- Convertir fechas y ordenar ---
df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date")

# --- Vista general ---
print("📅 Rango temporal:", df["Date"].min(), "→", df["Date"].max())
print("\n📋 Primeras filas:")
print(df.head())
print("\n📈 Información del DataFrame:")
df.info()
print("\n🔢 Estadísticas descriptivas:")
print(df.describe())

# --- Comprobar valores nulos ---
print("\n❌ Valores nulos por columna:")
print(df.isnull().sum())

# --- Gráficos ---
# Precio de cierre
plt.figure(figsize=(12,5))
plt.plot(df["Date"], df["Close"], label="Precio de cierre", color="steelblue")
plt.title("Evolución del precio de cierre de Nike")
plt.xlabel("Fecha")
plt.ylabel("Precio de cierre ($)")
plt.legend()
plt.tight_layout()
plt.show()

# Volumen de operaciones
plt.figure(figsize=(12,5))
plt.bar(df["Date"], df["Volume"], color="gray")
plt.title("Volumen de operaciones diarias")
plt.xlabel("Fecha")
plt.ylabel("Volumen")
plt.tight_layout()
plt.show()

# Distribución del precio de cierre
plt.figure(figsize=(8,5))
sns.histplot(df["Close"], kde=True, color="skyblue")
plt.title("Distribución del precio de cierre")
plt.xlabel("Precio de cierre ($)")
plt.tight_layout()
plt.show()

# Relación Apertura vs Cierre
plt.figure(figsize=(6,6))
sns.scatterplot(x="Open", y="Close", data=df, alpha=0.6)
plt.title("Relación entre precio de apertura y cierre")
plt.xlabel("Apertura")
plt.ylabel("Cierre")
plt.tight_layout()
plt.show()

# Retornos diarios
df["Daily_Return"] = df["Close"].pct_change() * 100
plt.figure(figsize=(12,5))
plt.plot(df["Date"], df["Daily_Return"], color="tomato", alpha=0.8)
plt.axhline(0, color="black", linestyle="--", linewidth=1)
plt.title("Retornos diarios (%)")
plt.xlabel("Fecha")
plt.ylabel("Retorno diario (%)")
plt.tight_layout()
plt.show()

print("\n📉 Estadísticas de los retornos diarios:")
print(df["Daily_Return"].describe())

# Matriz de correlación
plt.figure(figsize=(6,5))
sns.heatmap(df[["Open","High","Low","Close","Volume"]].corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlaciones entre variables")
plt.tight_layout()
plt.show()