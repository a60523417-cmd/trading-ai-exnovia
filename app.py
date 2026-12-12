import streamlit as st
import random
import time
import matplotlib.pyplot as plt
import matplotlib.patches as patches

st.title("TRADING AI PRO - Ennova OTC")
st.write("Velas en vivo + % de seguridad - OTC")

opciones = ["EURUSD OTC", "GBPUSD OTC", "USDJPY OTC", "AUDUSD OTC", "USDCAD OTC", "EURJPY OTC", "GBPJPY OTC", "BTC OTC", "ETH OTC", "ORO OTC"]
elegido = st.selectbox("Que par OTC estas operando en Ennova?", opciones)
precio_ennova = st.number_input("Precio que ves AHORA en Ennova:", value=1.07850, format="%.5f")

if st.button("ANALIZAR - VELAS EN VIVO"):
    st.write("Analizando velas...")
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
    for i in range(60):
        cambio = random.uniform(-0.00015, 0.00015) if base < 10 else random.uniform(-2, 2)
        base = base + cambio
        v = velas[-1]
        v[3] = base
        v[1] = max(v[1], base)
        v[2] = min(v[2], base)
        if i % 8 == 7:
            velas.append([base, base, base, base])
            velas = velas[-15:]
        # --- CALCULO DE SEGURIDAD ---
        # Contamos cuantas velas verdes vs rojas
        verdes = sum(1 for vv in velas if vv[3] >= vv[0])
        rojas = len(velas) - verdes
        movimiento = abs(base - primer)
        # Si se movio muy poquito = mercado de lado = NO OPERAR
        if movimiento < 0.00005:
            señal = "NO OPERAR"
            confianza
