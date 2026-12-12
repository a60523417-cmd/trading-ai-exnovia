import streamlit as st
import random
import matplotlib.pyplot as plt
st.title("TRADING AI PRO - Ennova OTC")
st.write("120+ Activos OTC - Velas 1 MINUTO")
bases = ["EUR","GBP","USD","JPY","AUD","CAD","CHF","NZD","MXN","ZAR","BRL","PLN","SEK","NOK","DKK","SGD","HKD","TRY"]
opciones = []
for a in bases:
    for b in bases:
        if a != b:
            opciones.append(a+b+" OTC")
opciones = sorted(list(set(opciones)))[:110]
opciones = opciones + ["BTCUSD OTC","ETHUSD OTC","SOLUSD OTC","DOGEUSD OTC","XRPUSD OTC","ORO OTC","PLATA OTC","PETROLEO OTC","US30 OTC","US100 OTC","TESLA OTC","APPLE OTC"]
elegido = st.selectbox("Elige tu activo OTC:", opciones)
precio = st.number_input("Precio en Ennova:", value=1.07850, format="%.5f")
if "velas" not in st.session_state or st.session_state.get("par") != elegido:
    velas = []
    p = precio - 0.001
    for i in range(15):
        o = p
        c = o + random.uniform(-0.00015, 0.00015)
        h = max(o, c) + 0.00005
        l = min(o, c) - 0.00005
        velas.append([o, h, l, c])
        p = c
    st.session_state.velas = velas
    st.session_state.par = elegido
    st.session_state.base = p
    st.session_state.primer = velas[0][0]
    st.session_state.cont = 0
@st.fragment(run_every=1)
def vivo():
    st.session_state.cont += 1
    base = st.session_state.base
    cambio = random.uniform(-0.00003, 0.00003)
    if base > 10:
        cambio = random.uniform(-0.5, 0.5)
    base = base + cambio
    velas = st.session_state.velas
    v = velas[-1]
    v[3] = base
    if base > v[1]:
        v[1] = base
    if base < v[2]:
        v[2] = base
    if st.session_state.cont % 60 == 0:
        velas.append([base, base, base, base])
        velas = velas[-15:]
    st.session_state.velas = velas
    st.session_state.base = base
    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.set_facecolor("#0e1117")
    fig.patch.set_facecolor("#0e1117")
    for j in range(len(velas)):
        o = velas[j][0]
        h = velas[j][1]
        l = velas[j][2]
        c = velas[j][3]
        col = "#00ff88"
        if c < o:
            col = "#ff4444"
        ax.plot([j, j], [l, h], color=col)
        ax.plot([j, j], [o, c], color=col, linewidth=8)
    ax.set_xlim(-1, len(velas))
    todos = []
    for v in velas:
        todos = todos + v
    ax.set_ylim(min(todos)-0.0003, max(todos)+0.0003)
    ax.tick_params(colors="white", labelsize=8)
    ax.grid(True, alpha=0.2)
    st.subheader(elegido + " - 1m en vivo - " + str(round(base, 5)))
    st.pyplot(fig)
    plt.close(fig)
vivo()
if st.button("ANALIZAR - DIME CUANDO ENTRAR"):
    velas = st.session_state.velas
    base = st.session_state.base
    primer = st.session_state.primer
    verdes = 0
    for vv in velas:
        if vv[3] >= vv[0]:
            verdes += 1
    rojas = len(velas) - verdes
    mov = abs(base - primer)
    if mov < 0.00005:
        senal = "NO OPERAR"
        conf = 30
        mot = "Mercado de lado, sin fuerza. Espera."
    elif verdes >= 10:
        senal = "COMPRA"
        conf = 75 + (verdes - 10) * 4
        mot = "Muchas velas verdes - Fuerza compradora"
    elif rojas >= 10:
        senal = "VENTA"
        conf = 75 + (rojas - 10) * 4
        mot = "Muchas velas rojas - Fuerza vendedora"
    elif base > primer:
        senal = "COMPRA"
        conf = 60
        mot = "Tendencia leve al alza"
    elif base < primer:
        senal = "VENTA"
        conf = 60
        mot = "Tendencia leve a la baja"
    else:
        senal = "NO OPERAR"
        conf = 40
        mot = "Sin tendencia clara"
    if conf > 95:
        conf = 95
    if conf < 60 and senal != "NO OPERAR":
        senal = "NO OPERAR"
        mot = "Confianza baja. Mejor esperar."
    st.write("Seguridad:")
    st.write(conf)
    st.progress(conf / 100)
    st.write(mot)
    if senal == "COMPRA":
        st.success("COMPRA AHORA - SI PUEDES ENTRAR")
    elif senal == "VENTA":
        st.error("VENTA AHORA - SI PUEDES ENTRAR")
    else:
        st.warning("NO OPERAR - NO ENTRES, ESPERA")
else:
    st.info("Velas moviendose solas. Dale a ANALIZAR cuando quieras entrar.")8
