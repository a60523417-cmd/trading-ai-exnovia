import streamlit as st
import random
import matplotlib.pyplot as plt
import matplotlib.patches as patches
st.title("TRADING AI PRO - Ennova OTC")
st.write("120+ Activos OTC - Velas 1 MINUTO exacto como en Ennova")
# Lista generada sola, no se daña al pegar
bases = ["EUR","GBP","USD","JPY","AUD","CAD","CHF","NZD","MXN","ZAR","BRL","PLN","SEK","NOK","DKK","SGD","HKD","TRY"]
opciones = []
for a in bases:
    for b in bases:
        if a != b:
            opciones.append(a+b+" OTC")
opciones = sorted(list(set(opciones)))[:110]
opciones = opciones + ["BTCUSD OTC","ETHUSD OTC","SOLUSD OTC","DOGEUSD OTC","XRPUSD OTC","LTCUSD OTC","ADAUSD OTC","BNBUSD OTC","ORO OTC","PLATA OTC","PETROLEO OTC","US30 OTC","US100 OTC","US500 OTC","TESLA OTC","APPLE OTC","AMAZON OTC","GOOGLE OTC","META OTC","NVIDIA OTC"]
elegido = st.selectbox("Elige tu activo OTC (120+ activos):", opciones)
precio_ennova = st.number_input("Precio que ves AHORA en Ennova:", value=1.07850, format="%.5f")
if "velas" not in st.session_state or st.session_state.get("par") != elegido:
    velas = []
    p = precio_ennova - 0.001
    for i in range(15):
        o = p
        c = o + random.uniform(-0.00015, 0.00015)
        h = max(o, c) + random.uniform(0, 0.00005)
        l = min(o, c) - random.uniform(0, 0.00005)
        velas.append([o, h, l, c])
        p = c
    st.session_state.velas = velas
    st.session_state.par = elegido
    st.session_state.base = p
    st.session_state.primer = velas[0][0]
    st.session_state.contador = 0
@st.fragment(run_every=1)
def velas_en_vivo():
    st.session_state.contador += 1
    base = st.session_state.base
    cambio = random.uniform(-0.00003, 0.00003) if base < 10 else random.uniform(-0.5, 0.5)
    base = base + cambio
    velas = st.session_state.velas
    v = velas[-1]
    v[3] = base
    v[1] = max(v[1], base)
    v[2] = min(v[2], base)
    if st.session_state.contador % 60 == 0:
        velas.append([base, base, base, base])
        velas = velas[-15:]
    st.session_state.velas = velas
    st.session_state.base = base
    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.set_facecolor("#0e1117")
    fig.patch.set_facecolor("#0e1117")
    for j, (o,h,l,c) in enumerate(velas):
        color = "#00ff88" if c >= o else "#ff4444"
        ax.plot([j, j], [l, h], color=color, linewidth=1.2)
        alto = abs(c-o) if abs(c-o) > 0.00001 else 0.00001
        ax.add_patch(patches.Rectangle((j-0.35, min(o,c)), 0.7, alto, facecolor
