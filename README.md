# Nike Stock Analysis 📈

Análisis histórico del precio de cierre de Nike (NKE) y predicción con **ARIMA**.  
Este proyecto está organizado como un portfolio de análisis de datos, con limpieza, exploración, visualización y forecasting.

---

## 📂 Estructura del proyecto

nike-stock-analysis/
<br>│├── data/ # Dataset CSV de Nike<br>│ └── Nike_historical_data.csv<br>├── notebooks/ # Notebooks del análisis<br>│ ├── 01_data_cleaning.ipynb<br>│ ├── 02_eda_visualization.ipynb<br>│ └── 03_model_forecasting.ipynb<br>├── reports/ # Resultados gráficos y reportes<br>│ └── forecast_arima.png<br>├── src/ # Código modular<br>│ ├── data_preprocessing.py<br>│ ├── forecasting.py<br>├── README.md # Este archivo<br>└── requirements.txt # Dependencias Python

yaml
Copiar código

---

## 📝 Descripción del proyecto

1. **Data Cleaning** (`01_data_cleaning.ipynb`):  
   - Limpieza de datos históricos de Nike.  
   - Conversión de fechas y manejo de valores faltantes.  

2. **EDA & Visualización** (`02_eda_visualization.ipynb`):  
   - Gráficos de precios de cierre, volumen y retornos diarios.  
   - Análisis de tendencias y patrones estacionales.  

3. **Forecasting con ARIMA** (`03_model_forecasting.ipynb`):  
   - Modelo ARIMA(5,1,0) para predecir los últimos 90 días del precio de cierre.  
   - Métricas: MSE, MAE, RMSE.  
   - Gráfico comparando entrenamiento, test y predicción.  

---

## ⚡ Instalación

**1. Clonar el repositorio:**
git clone <URL_DEL_REPO>
cd nike-stock-analysis

**2. Crear un entorno virtual (opcional pero recomendado):**
python -m venv venv
source venv/bin/activate  # Linux / macOS
venv\Scripts\activate     # Windows

**3.Instalar dependencias:**
pip install -r requirements.txt

---

## 🚀 Uso

**1.Abrir Jupyter Notebook:**
jupyter notebook

**2.Ejecutar cada notebook por orden:**
01_data_cleaning.ipynb
02_eda_visualization.ipynb
03_model_forecasting.ipynb

**3.Ver gráficos y resultados en reports/.**

---

## 📊 Resultados
Gráficos de exploración y predicción listos para portfolio.
Métricas de forecasting calculadas automáticamente.
<img width="3600" height="1500" alt="forecast_arima" src="https://github.com/user-attachments/assets/ce7fd56d-3f95-4800-a02d-f199756579b9" />


---

## 🔗 Referencias
Yahoo Finance – Nike Historical Data
ARIMA – statsmodels documentation
