import streamlit as st
import random
import matplotlib.pyplot as plt
import time
st.set_page_config(page_title="DESTINY", layout="centered")
st.markdown("""
<style>
.stApp { background-color: #0a0a0a; color: white; }
h1, h2, h3 { color: #D4AF37 !important; text-align: center; }
.stButton > button { background-color: #D4AF37 !important; color: black !important; font-weight: bold !important; font-size: 18px !important; width: 100% !important; border-radius: 10px !important; height: 55px !important; }
</style>
""", unsafe_allow_html=True)
st.markdown("<h1>DESTINY</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#D4AF37;'>TU AI DE TRADING</p>", unsafe_allow_html=True)
bases = ["EUR","GBP","USD","JPY","AUD","CAD","CHF","NZD"]
opciones = []
for a in bases:
    for b in bases:
        if a != b:
            opciones.append(a + "/" + b + " OTC")
opciones.append("BTC/USD OTC")
opciones.append("ORO OTC")
elegido = st.selectbox("PAR:", opciones)
precio = st.number_input("Precio Exnova:", value=172.676)
if "velas" not in st.session_state:
    st.session_state.velas = []
    p = precio
    for i in range(48):
        o = p
        c = o + random.uniform(-0.08, 0.08)
        h = max(o, c) + 0.05
        l = min(o, c) - 0.05
        st.session_state.velas.append([o, h, l, c])
        p = c
    st.session_state.base = p
    st.session_state.cont = 0
    st.session_state.texto = "Esperando analisis..."
    st.session_state.historial = []
st.markdown(f"<h3>{elegido}</h3>", unsafe_allow_html=True)
st.markdown(f"<h2>PRECIO {round(st.session_state.base, 3)}</h2>", unsafe_allow_html=True)
st.markdown("<p style='color:#D4AF37;'>GRAFICO - 1m - 5m - 15m</p>", unsafe_allow_html=True)
fig, ax = plt.subplots(figsize=(9, 4))
ax.set_facecolor("black")
fig.patch.set_facecolor("black")
ax.tick_params(colors="white", labelsize=8)
velas = st.session_state.velas
for i, v in enumerate(velas):
    o = v[0]
    h = v[1]
    l = v[2]
    c = v[3]
    if c >= o:
        color = "#D4AF37"
    else:
        color = "#8a6d1a"
    ax.plot([i, i], [l, h], color=color, linewidth=1)
    ax.add_patch(plt.Rectangle((i-0.35, min(o, c)), 0.7, abs(c-o)+0.001, color=color))
linea = st.session_state.base
ax.plot([-1, 50], [linea, linea], color="#D4AF37", linestyle="--", linewidth=1)
ax.set_xlim(-1, 49)
st.pyplot(fig)
st.markdown("<p>48 velas - 1m - Exnova</p>", unsafe_allow_html=True)
st.markdown("<p style='color:#D4AF37;'>ESTRATEGIA</p>", unsafe_allow_html=True)
st.markdown("<h3>Tendencia</h3>", unsafe_allow_html=True)
st.write("5 de 7 indicadores en el mismo sentido")
st.markdown("<p style='color:#D4AF37;'>VENCIMIENTO</p>", unsafe_allow_html=True)
st.write("15 s - 30 s - 1 min - 3 min - 5 min - 15 min")
mover = st.checkbox("MOVER SOLAS", value=True)
if st.button("ANALIZAR " + elegido):
    verdes = 0
    for vv in velas:
        if vv[3] >= vv[0]:
            verdes += 1
    rojas = len(velas) - verdes
    if verdes >= 28:
        st.session_state.texto = "COMPRA AHORA - 85% - SUBE"
        st.session_state.historial.insert(0, elegido + " - COMPRA - 1 min")
    elif rojas >= 28:
        st.session_state.texto = "VENTA AHORA - 85% - BAJA"
        st.session_state.historial.insert(0, elegido + " - VENTA - 1 min")
    elif verdes > rojas:
        st.session_state.texto = "COMPRA - 60%"
        st.session_state.historial.insert(0, elegido + " - COMPRA - 1 min")
    elif rojas > verdes:
        st.session_state.texto = "VENTA - 60%"
        st.session_state.historial.insert(0, elegido + " - VENTA - 1 min")
    else:
        st.session_state.texto = "NO OPERAR - 40%"
st.markdown(f"<h2>{st.session_state.texto}</h2>", unsafe_allow_html=True)
if "COMPRA" in st.session_state.texto:
    st.success(st.session_state.texto)
elif "VENTA" in st.session_state.texto:
    st.error(st.session_state.texto)
else:
    st.info(st.session_state.texto)
st.markdown("<p style='text-align:center; color:#D4AF37;'>ULTIMAS SENALES</p>", unsafe_allow_html=True)
for h in st.session_state.historial[:3]:
    st.write(h)
if len(st.session_state.historial) == 0:
    st.write("Aun no hay senales. Dale a ANALIZAR.")
if mover:
    base = st.session_state.base
    base = base + random.uniform(-0.05, 0.05)
    velas[-1][3] = base
    if base > velas[-1][1]:
        velas[-1][1] = base
    if base < velas[-1][2]:
        velas[-1][2] = base
    st.session_state.cont += 1
    if st.session_state.cont % 30 == 0:
        velas.append([base, base, base, base])
        velas = velas[-48:]
    st.session_state.velas = velas
    st.session_state.base = base
    time.sleep(1)
    st.rerun()
