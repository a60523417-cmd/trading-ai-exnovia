import streamlit as st
import random
import time
import matplotlib.pyplot as plt
import matplotlib.patches as patches

st.title("TRADING AI PRO - Ennova OTC")
st.write("Velas de 1 MINUTO moviendose solas - OTC")

opciones = ["EURUSD OTC", "GBPUSD OTC", "USDJPY OTC", "AUDUSD OTC", "USDCAD OTC", "EURJPY OTC", "GBPJPY OTC", "BTC OTC", "ETH OTC", "ORO OTC"]
elegido = st.selectbox("Que par OTC estas operando en Ennova?", opciones)
precio_ennova = st.number_input("Precio que ves AHORA en Ennova:", value=1.07850, format="%.5f")

# Velas iniciales de 1 minuto
base = precio_ennova
primer = base
velas = []
p = base - 0.001
for i in range(15):
    o = p
    c = o + random.uniform(-0.0002, 0.0002)
    h = max(o, c) + random.uniform(0, 0.0001)
    l = min(o, c) - random.uniform(0, 0.0001)
    velas.append([o, h, l, c])
    p = c
base = p

lugar_grafico = st.empty()
lugar_texto = st.empty()

# Se mueve solo al
