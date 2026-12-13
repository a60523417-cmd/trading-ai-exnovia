import streamlit as st
import random
import matplotlib.pyplot as plt
import time
st.set_page_config(page_title="DESTINY", layout="centered")
st.markdown("""
<style>
.stApp { background-color: #0a0a0a; color: white; }
div[data-testid="stVerticalBlock"] { background-color: #0a0a0a; }
h1, h2, h3 { color: #D4AF37 !important; text-align: center; }
.stButton > button { background-color: #D4AF37 !important; color: black !important; font-weight: bold !important; font-size: 18px !important; width: 100% !important; border-radius: 10px !important; border: none !important; height: 55px !important; }
div[data-testid="stSelectbox"] label { color: #D4AF37 !important; }
</style>
""", unsafe_allow_html=True)
st.markdown("<h1>✦ DESTINY ✦</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#D4AF37;'>TU AI DE TRADING</p>", unsafe_allow_html=True)
bases = ["EUR","GBP","USD","JPY","AUD","CAD","CHF","NZD"]
opciones = []
for a in bases:
    for b in bases:
        if a != b:
            opciones.append(a + "/" + b + " OTC")
opciones.append("BTC/USD OTC")
opciones.append("ORO OTC")
elegido = st.selectbox("PAR:", opciones, index=opciones.index("EUR/JPY OTC") if "EUR/JPY OTC" in opciones else 0)
precio_base = 172.676 if "JPY" in elegido else 1.54785
precio = st.number_input("Precio Exnova:", value=float(precio_base))
if "velas" not in st.session_state:
    st.session_state.velas = []
    p = precio
    for i in range(48):
        o = p
        c = o + random.uniform(-0.08, 0.08) if "JPY" in elegido else o + random.uniform(-0.0004, 0.0004)
        h = max(o, c) + 0.05 if "JPY" in elegido else max(o, c) + 0.0001
        l = min(o, c) - 0.05 if "JPY" in elegido else min(o, c) - 0.0001
        st.session_state.velas.append([o, h, l, c])
        p = c
    st.session_state.base = p
    st.session_state.cont = 0
    st.session_state.texto = "Esperando analisis..."
    st.session_state.historial = []
if "texto" not in st.session_state:
    st.session_state.texto = "Esperando analisis..."
st.markdown(f"<div style='border:1px solid #D4AF37; padding:15px; border-radius:15px; background:#111;'><h3 style='text-align:left;'>{elegido}</h3><p>OTC ◆ abierto</p><h2 style='text-align:right;'>PRECIO ACTUAL<br>{round(st.session_state.base, 3)}</h2></div>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("<p style='color:#D4AF37;'>◆ GRÁFICO &nbsp;&nbsp; 1m &nbsp; 5m &nbsp; 15m</p>", unsafe_allow_html=True)
fig, ax = plt.subplots(figsize=(9, 4))
ax.set_facecolor("black")
fig.patch.set_facecolor("black")
ax.tick_params(colors="white", labelsize=8)
ax.grid(False)
velas = st.session_state.velas
for i, v in enumerate(velas):
    o, h, l, c = v
    if c >= o:
        color = "#D4AF37"
    else:
        color = "#8a6d1a"
    ax.plot([i, i], [l, h], color=color, linewidth=1)
    ax.add_patch(plt.Rectangle((i-0.35, min(o, c)), 0.7, abs(c-o)+0.001, color=color))
ax.plot([-1, 50], [st.session_state.base, st.session_state.base], color="#D4AF37", linestyle="--", linewidth=1
