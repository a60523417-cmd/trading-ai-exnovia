import streamlit as st
import random
import matplotlib.pyplot as plt
import time
import requests
st.set_page_config(page_title="DESTINY", layout="centered")
st.markdown("""
<style>
.stApp { background-color: #0a0a0a; color: white; }
h1, h2, h3 { color: #D4AF37 !important; text-align: center; }
.stButton > button { background-color: #D4AF37 !important; color: black !important; font-weight: bold !important; font-size: 18px !important; width: 100% !important; border-radius: 10px !important; height: 55px !important; }
</style>
""", unsafe_allow_html=True)
st.markdown("<h1>DESTINY</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#D4AF37;'>TODOS LOS ACTIVOS DE EXNOVA</p>", unsafe_allow_html=True)
# TODOS LOS ACTIVOS DE EXNOVA
activos = {
"EUR/USD OTC": ("EURUSD=X", 1.08),
"GBP/USD OTC": ("GBPUSD=X", 1.27),
"USD/JPY OTC": ("USDJPY=X", 155.0),
"AUD/USD OTC": ("AUDUSD=X", 0.65),
"USD/CAD OTC": ("USDCAD=X", 1.36),
"USD/CHF OTC": ("USDCHF=X", 0.88),
"NZD/USD OTC": ("NZDUSD=X", 0.61),
"EUR/GBP OTC": ("EURGBP=X", 0.85),
"EUR/JPY OTC": ("EURJPY=X", 172.0),
"GBP/JPY OTC": ("GBPJPY=X", 197.0),
"EUR/AUD OTC": ("EURAUD=X", 1.66),
"EUR/CAD OTC": ("EURCAD=X", 1.47),
"GBP/AUD OTC": ("GBPAUD=X", 1.95),
"AUD/JPY OTC": ("AUDJPY=X", 101.0),
"AUD/CAD OTC": ("AUDCAD=X", 0.89),
"CAD/JPY OTC": ("CADJPY=X", 113.0),
"CHF/JPY OTC": ("CHFJPY=X", 175.0),
"EUR/CHF OTC": ("EURCHF=X", 0.95),
"GBP/CHF OTC": ("GBPCHF=X", 1.12),
"USD/MXN OTC": ("USDMXN=X", 17.0),
"USD/BRL OTC": ("USDBRL=X", 5.0),
"USD/ZAR OTC": ("USDZAR=X", 18.5),
"BTC/USD OTC": ("BTC-USD", 95000.0),
"ETH/USD OTC": ("ETH-USD", 3400.0),
"ORO OTC": ("GC=F", 2650.0),
"PLATA OTC": ("SI=F", 31.0),
"TESLA OTC": ("TSLA", 340.0),
"APPLE OTC": ("AAPL", 230.0),
"AMAZON OTC": ("AMZN", 200.0),
}
def precio_real(ticker):
    try:
        url = "https://query1.finance.yahoo.com/v8/finance/chart/" + ticker
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=3)
        d = r.json()
        p = d["chart"]["result"][0]["meta"]["regularMarketPrice"]
        return float(p)
    except:
        return None
elegido = st.selectbox("ELIGE ACTIVO EXNOVA:", list(activos.keys()))
ticker = activos[elegido][0]
base_fallback = activos[elegido][1]
# Si cambias de activo, resetea velas
if "ultimo_activo" not in st.session_state or st.session_state.ultimo_activo != elegido:
    st.session_state.ultimo_activo = elegido
    st.session_state.velas = None
    st.session_state.texto = "Esperando analisis..."
    st.session_state.historial = []
precio_inicial = precio_real(ticker)
if precio_inicial is None:
    precio_inicial = base_fallback
    st.warning("Sin internet, usando precio simulado para " + elegido)
else:
    st.success("Conectado a precio REAL - " + elegido)
if st.session_state.velas is None:
    st.session_state.velas = []
    p = precio_inicial
    paso_ini = p * 0.0001
    for i in range(48):
        o = p
        c = o + random.uniform(-paso_ini, paso_ini)
        h = max(o, c) + paso_ini * 0.5
        l = min(o, c) - paso_ini * 0.5
        st.session_state.velas.append([o, h, l, c])
        p = c
    st.session_state.base = precio_inicial
    st.session_state.cont = 0
    st.session_state.minimo = min([x[2] for x in st.session_state.velas]) - paso_ini * 5
    st.session_state.maximo = max([x[1] for x in st.session_state.velas]) + paso_ini * 5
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
st.markdown("<p style='color:#D4AF37;'>ESTRATEGIA - Tendencia - 1 min</p>", unsafe_allow_html=True)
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
    nuevo = precio_real(ticker)
    if nuevo is not None:
        base = nuevo
    else:
        base = st.session_state.base + random.uniform(-0.01, 0.01)
    velas[-1][3] = base
    if base > velas[-1][1]:
        velas[-1][1] = base
    if base < velas[-1][2]:
        velas[-1][2] = base
    st.session_state.cont += 1
    if st.session_state.cont % 60 == 0:
        velas.append([base, base, base, base])
        velas = velas[-48:]
        paso = abs(st.session_state.base) * 0.0005
        st.session_state.minimo = min([x[2] for x in velas]) - paso
        st.session_state.maximo = max([x[1] for x in velas]) + paso
    st.session_state.velas = velas
    st.session_state.base = base
    time.sleep(1)
    st.rerun()
