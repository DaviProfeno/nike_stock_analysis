import pandas as pd
import matplotlib.pyplot as plt

#Loading Nike historical stock data
df = pd.read_csv("data/Nike_historical_data.csv")

#Convert to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Ordenar cronológicamente 
df = df.sort_values("Date")

# Crear columnas auxiliares
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month_name()

# Mostrar información básica
print(df.info())
print(df.describe())

# Visualización del precio de cierre
plt.figure(figsize=(10, 5))
plt.plot(df["Date"], df["Close"], color="blue")
plt.title("Evolución del precio de cierre de Nike (NKE)")
plt.xlabel("Fecha")
plt.ylabel("Precio de cierre (USD)")
plt.grid(True)
plt.show()