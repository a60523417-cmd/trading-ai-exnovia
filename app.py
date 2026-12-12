 import streamlit as st
import random
import matplotlib.pyplot as plt
import matplotlib.patches as patches

st.title("TRADING AI PRO - Ennova OTC")
st.write("Velas de 1 MINUTO moviendose solas - OTC")

opciones = ["EURUSD OTC", "GBPUSD OTC", "USDJPY OTC", "AUDUSD OTC", "USDCAD OTC", "EURJPY OTC", "GBPJPY OTC", "BTC OTC", "ETH OTC", "ORO OTC"]
elegido = st.selectbox("Que par OTC estas operando en Ennova?", opciones)
precio_ennova = st.number_input("Precio que ves AHORA en Ennova:", value=1.07850, format="%.5f")

# Guardamos las velas
if "velas" not in st.session_state or st.session_state.get("par") != elegido:
    velas = []
    p = precio_ennova - 0.001
    for i in range(15):
        o = p
        c = o + random.uniform(-0.0002, 0.0002)
        h = max(o, c) + random.uniform(0, 0.0001)
        l = min(o, c) - random.uniform(0, 0.0001)
        velas.append([o, h, l, c])
        p = c
    st.session_state.velas = velas
    st.session_state.par = elegido
    st.session_state.base = p
    st.session_state.primer = velas[0][0]
    st.session_state.contador = 0

# ESTO ES LO QUE HACE QUE SE MUEVA SOLO CADA 1 SEGUNDO
@st.fragment(run_every=1)
def velas_en_vivo():
    st.session_state.contador += 1
    base = st.session_state.base
    cambio = random.uniform(-0.00012, 0.00012) if base < 10 else random.uniform(-2, 2)
    base = base + cambio
    velas = st.session_state.velas
    v = velas[-1]
    v[3] = base
    v[1] = max(v[1], base)
    v[2] = min(v[2], base)
    if st.session_state.contador % 10 == 0:
        velas.append([base, base, base, base])
        velas = velas[-15:]
    st.session_state.velas = velas
    st.session_state.base = base

    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.set_facecolor("#0e1117")
    fig.patch.set_facecolor("#0e1117")
    for j, (o,h,l,c) in enumerate(velas):
        color = "#00ff88" if c >= o else "#ff4444"
        ax.plot([j, j], [l, h], color=color, linewidth=1.5)
        alto = abs(c-o) if abs(c-o) > 0.00001 else 0.00001
        ax.add_patch(patches.Rectangle((j-0.35, min(o,c)), 0.7, alto, facecolor=color, edgecolor=color))
    ax.set_xlim(-1, len(velas))
    todos = [x for v in velas for x in v]
    ax.set_ylim(min(todos)-0.0003, max(todos)+0.0003)
    ax.tick_params(colors="white", labelsize=8)
    ax.grid(True, alpha=0.2)
    ax.set_xlabel("Velas de 1 minuto - Moviendose solas", color="white")
    st.subheader(f"{elegido} - Velas 1m en vivo - {base:.5f}")
    st.pyplot(fig)
    plt.close(fig)

velas_en_vivo()

# CUANDO LE DAS A ANALIZAR TE DICE CUANDO ENTRAR
if st.button("ANALIZAR - DIME CUANDO ENTRAR"):
    velas = st.session_state.velas
    base = st.session_state.base
    primer = st.session_state.primer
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
        confianza = 75 + (rojas - 10) * 4
        motivo = f"{rojas} velas rojas de 1m de {len(velas)} - Fuerza vendedora"
    elif base > primer:
        señal = "COMPRA"
        confianza = 60 + int(movimiento * 10000)
        motivo = "Tendencia leve al alza en 1m"
    elif base < primer:
        señal = "VENTA"
        confianza = 60 + int(movimiento * 10000)
        motivo = "Tendencia leve a la baja en 1m"
    else:
        señal = "NO OPERAR"
        confianza = 40
        motivo = "Sin tendencia clara en 1m"
    confianza = max(30, min(95, confianza))
    if confianza < 60 and señal != "NO OPERAR":
        señal = "NO OPERAR"
        motivo = f"Confianza baja ({confianza}%). Mejor esperar."
    st.write(f"Seguridad: {confianza}%")
    st.progress(confianza / 100)
    st.write(motivo)
    if señal == "COMPRA":
        st.success(f"COMPRA AHORA en 1m - {confianza}% - SI PUEDES ENTRAR")
    elif señal == "VENTA":
        st.error(f"VENTA AHORA en 1m - {confianza}% - SI PUEDES ENTRAR")
    else:
        st.warning(f"NO OPERAR - {confianza}% - NO ENTRES, ESPERA")
else:
    st.info("Las velas se estan moviendo solas arriba. Cuando quieras saber si entras, dale a ANALIZAR.")
