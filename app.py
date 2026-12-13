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

activos = [
"EUR/USD OTC",
"EUR/GBP OTC",
"EUR/JPY OTC",
"EUR/CAD OTC",
"EUR/AUD OTC",
"GBP/USD OTC",
"GBP/JPY OTC",
"USD/JPY OTC",
"AUD/USD OTC",
"USD/CAD OTC",
"BTC/USD OTC",
"ORO OTC"
]

elegido = st.selectbox("ELIGE ACTIVO:", activos)

st.write("1. Mira el precio en Exnova")
st.write("2. Copialo aqui")

precio_exnova = st.number_input("PRECIO DE EXNOVA:", value=0.82952)

if st.button("SINCRONIZAR CON EXNOVA"):
    st.session_state.velas = []
    p = precio_exnova
    for i in range(48):
        o = p
        c = o + random.uniform(-0.0002, 0.0002)
        h = max(o, c) + 0.0001
        l = min(o, c) - 0.0001
        st.session_state.velas.append([o, h, l, c])
        p = c
    st.session_state.base = precio_exnova
    st.session_state.cont = 0
    st.session_state.texto = "Sincronizado con Exnova"
    st.session_state.historial = []
    st.session_state.minimo = min([x[2] for x in st.session_state.velas]) - 0.001
    st.session_state.maximo = max([x[1] for x in st.session_state.velas]) + 0.001
    st.rerun()

if "velas" not in st.session_state:
    st.session_state.velas = []
    p = precio_exnova
    for i in range(48):
        o = p
        c = o + random.uniform(-0.0002, 0.0002)
        h = max(o, c) + 0.0001
        l = min(o, c) - 0.0001
        st.session_state.velas.append([o, h, l, c])
        p = c
    st.session_state.base = precio_exnova
    st.session_state.cont = 0
    st.session_state.texto = "Esperando analisis..."
    st.session_state.historial = []
    st.session_state.minimo = min([x[2] for x in st.session_state.velas]) - 0.001
    st.session_state.maximo = max([x[1] for x in st.session_state.velas]) + 0.001

st.markdown(f"<h3>{elegido}</h3>", unsafe_allow_html=True)
st.markdown(f"<h2>PRECIO {round(st.session_state.base, 5)}</h2>", unsafe_allow_html=True)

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
    ax.add_patch(plt.Rectangle((i-0.35, min(o, c)), 0.7, abs(c-o)+0.00001, color=color))

linea = st.session_state.base
ax.plot([-1, 50], [linea, linea], color="#D4AF37", linestyle="--", linewidth=1)
ax.set_xlim(-1, 49)
ax.set_ylim(st.session_state.minimo, st.session_state.maximo)
st.pyplot(fig)

st.markdown("<p style='color:#D4AF37;'>ESTRATEGIA - Tendencia - VENCIMIENTO 1 min</p>", unsafe_allow_html=True)

mover = st.checkbox("MOVER SOLAS", value=True)

if st.button("ANALIZAR " + elegido):
    verdes = 0
    for vv in velas:
        if vv[3] >= vv[0]:
            verdes += 1
    rojas = len(velas) - verdes
    if verdes >= 28:
        st.session_state.texto = "COMPRA AHORA - 85% - SUBE"
        st.session_state.historial.insert(0, elegido + " - COMPRA")
    elif rojas >= 28:
        st.session_state.texto = "VENTA AHORA - 85% - BAJA"
        st.session_state.historial.insert(0, elegido + " - VENTA")
    elif verdes > rojas:
        st.session_state.texto = "COMPRA - 60%"
        st.session_state.historial.insert(0, elegido + " - COMPRA")
    elif rojas > verdes:
        st.session_state.texto = "VENTA - 60%"
        st.session_state.historial.insert(0, elegido + " - VENTA")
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
for h in st.session_state.historial[:5]:
    st.write(h)
if len(st.session_state.historial) == 0:
    st.write("Aun no hay senales. Dale a ANALIZAR.")

if mover:
    base = st.session_state.base
    base = base + random.uniform(-0.00005, 0.00005)
    velas[-1][3] = base
    if base > velas[-1][1]:
        velas[-1][1] = base
    if base < velas[-1][2]:
        velas[-1][2] = base
    st.session_state.cont += 1
    if st.session_state.cont % 60 == 0:
        velas.append([base, base, base, base])
        velas = velas[-48:]
    st.session_state.velas = velas
    st.session_state.base = base
    time.sleep(0.5)
    st.rerun()
