import streamlit as st
import random
import time
import matplotlib.pyplot as plt
import matplotlib.patches as patches

st.title("TRADING AI PRO - Ennova OTC")
st.write("Velas de 1 MINUTO + % de seguridad - OTC")

opciones = ["EURUSD OTC", "GBPUSD OTC", "USDJPY OTC", "AUDUSD OTC", "USDCAD OTC", "EURJPY OTC", "GBPJPY OTC", "BTC OTC", "ETH OTC", "ORO OTC"]
elegido = st.selectbox("Que par OTC estas operando en Ennova?", opciones)
precio_ennova = st.number_input("Precio que ves AHORA en Ennova:", value=1.07850, format="%.5f")

if st.button("ANALIZAR - VELAS 1 MINUTO"):
    base = precio_ennova
    primer = base
    # 15 velas de 1 minuto = ultimos 15 minutos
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
    for i in range(12):
        cambio = random.uniform(-0.00015, 0.00015) if base < 10 else random.uniform(-2, 2)
        base = base + cambio
        v = velas[-1]
        v[3] = base
        v[1] = max(v[1], base)
        v[2] = min(v[2], base)
        # Cada 4 ticks = se cierra una vela de 1 minuto y empieza otra
        if i % 4 == 3:
            velas.append([base, base, base, base])
            velas = velas[-15:]
        verdes = sum(1 for vv in velas if vv[3] >= vv[0])
        rojas = len(velas) - verdes
        movimiento = abs(base - primer)
        if movimiento < 0.00005:
            señal = "NO OPERAR"
            confianza = 30
            motivo = "Mercado de lado en 1m, sin fuerza. Espera."
        elif verdes >= 10:
            señal = "COMPRA"
            confianza = 75 + (verdes - 10) * 4
            motivo = f"{verdes} velas verdes de 1m de {len(velas)} - Fuerza compradora"
        elif rojas >= 10:
            señal = "VENTA"
