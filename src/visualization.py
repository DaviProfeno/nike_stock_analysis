# src/visualization.py
import matplotlib.pyplot as plt
import seaborn as sns
import os

plt.style.use("seaborn-v0_8-whitegrid")
sns.set_palette("Set2")

def plot_close_price(df, save_path="../reports/eda_close_price.png"):
    plt.figure(figsize=(12,5))
    plt.plot(df["Date"], df["Close"], label="Precio de cierre", color="steelblue")
    plt.title("Evolución del precio de cierre de Nike")
    plt.xlabel("Fecha")
    plt.ylabel("Precio de cierre ($)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.show()

def plot_volume(df, save_path="../reports/eda_volume.png"):
    plt.figure(figsize=(12,5))
    plt.bar(df["Date"], df["Volume"], color="gray")
    plt.title("Volumen de operaciones diarias")
    plt.xlabel("Fecha")
    plt.ylabel("Volumen")
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.show()