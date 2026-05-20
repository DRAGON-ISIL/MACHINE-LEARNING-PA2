import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="COVID-19 Perú ML", layout="wide")
st.title("📊 Dashboard Epidemiológico & Predicción ML - Perú")
st.markdown("[🔗 Haz clic aquí para ver el Cuaderno de Código en Google Colab (Modo Lector)](https://colab.research.google.com/drive/1WWmOw-axUEliGbsdHxteNPSzwQ4icoNM?usp=sharing")
st.markdown("Este sistema interactivo consume los datos procesados y los modelos entrenados en Google Colab.")
st.set_page_config(page_title="COVID-19 Perú ML", layout="wide")
st.title("📊 Dashboard Epidemiológico & Predicción ML - Perú")
st.markdown("Este sistema interactivo consume los datos procesados y los modelos entrenados en Google Colab.")

# Cargar el dataset optimizado
@st.cache_data
def load_data():
    return pd.read_csv('resumen_covid_peru.csv')

df = load_data()

st.subheader("Análisis de Casos por Región")
depto = st.selectbox("Selecciona un Departamento:", df['DEPARTAMENTO'].unique())
df_filtrado = df[df['DEPARTAMENTO'] == depto]

fig, ax = plt.subplots(figsize=(10, 4))
sns.barplot(data=df_filtrado, x='SEXO', y='TOTAL_CASOS', estimator=sum, palette='pastel', ax=ax)
st.pyplot(fig)

st.info("¡Tu base de datos y tus modelos están listos para producción!")
