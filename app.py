import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="BTC Market Analyzer",
    page_icon="📊",
    layout="centered"
)

st.title("BTC Market Analyzer")
st.info("Eğitim paneli - Temsili veriler")

rng = np.random.default_rng(42)
prices = 47000 + np.cumsum(rng.normal(0, 150, 100))

df = pd.DataFrame({"Fiyat": prices})
df["EMA 20"] = df["Fiyat"].ewm(span=20).mean()
df["EMA 50"] = df["Fiyat"].ewm(span=50).mean()

st.subheader("Örnek fiyat grafiği")
st.line_chart(df)

st.subheader("Teknik analiz eğitimi")
st.write("EMA: Üstel hareketli ortalama.")
st.write("RSI: Göreceli güç endeksi.")
st.write("MACD: Hareketli ortalamaların yakınsaması ve ıraksaması.")

st.caption("Gerçek piyasa verisi veya işlem sinyali değildir.")
