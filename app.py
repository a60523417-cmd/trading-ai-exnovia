import streamlit as st
import yfinance as yf
import random
import time
import matplotlib.pyplot as plt
import matplotlib.patches as patches

st.title("TRADING AI PRO - Ennova OTC")
st.write("Velas reales en movimiento - OTC")

opciones = {
    "EURUSD OTC": "EURUSD=X",
    "GBPUSD OTC": "GBPUSD=X",
    "USDJPY OTC": "USDJPY=X",
    "AUDUSD OTC": "AUDUSD=X",
    "USDCAD OTC": "USDCAD=X",
    "EURJPY OTC": "EURJPY=X",
    "GBPJPY OTC": "GBPJPY=X",
    "BTC OTC": "BTC-USD",
    "ETH OTC": "ETH-USD",
    "ORO OTC": "GC=F",
}

elegido = st.selectbox("Que par OTC estas operando en Ennova?", list(opciones.keys()))
sim_yf = opciones[elegido]
precio_ennova = st.number_input("Precio que ves AHORA en Ennova:", value=0.0, format="%.5f")

if st.button("ANALIZAR - VELAS EN VIVO"):
    d = yf.download(sim_yf, period="1d", interval="1m", progress=False)
    d = d.tail(15)
    d.columns = [c[0] if isinstance(c, tuple) else c for c in d.columns]
    base = precio_ennova if precio_ennova > 0 else float(d['Close'].values.flatten()[-1])
    # Creamos velas iniciales desde datos reales
    velas = []
    for i in range(len(d)):
        o = float(d['Open'].values.flatten()[i])
        h = float(d['High'].values.flatten()[i])
        l = float(d['Low'].values.flatten()[i])
        c = float(d['Close'].values.flatten()[i])
        velas.append([o,h,l,c])
    # Ult
