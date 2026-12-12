import streamlit as st
import random
import plotly.graph_objects as go
st.title("TRADING AI PRO - Ennova OTC")
st.write("Velas 1 MINUTO - Como Ennova")
bases = ["EUR","GBP","USD","JPY","AUD","CAD","CHF","NZD"]
opciones = []
for a in bases:
    for b in bases:
        if a != b:
            opciones.append(a+b+" OTC")
opciones = opciones + ["BTCUSD OTC","ETHUSD OTC","ORO OTC","PLATA OTC","TESLA OTC","APPLE OTC"]
elegido = st.selectbox("Elige activo:", opciones)
precio = st.number_input("Precio en Ennova:", value=1.07850)
if "velas" not in st.session_state:
    st.session_state.velas = []
    p = precio - 0.001
    for i in range(15):
        o = p
        c = o + random.uniform(-0.00015, 0.00015)
        h = max(o,c) + 0.00005
        l = min(o,c) - 0.00005
        st.session_state.velas.append([o,h,l,c])
        p = c
    st.session_state.base = p
    st.session_state.cont = 0
@st.fragment(run_every=1)
def vivo():
    st.session_state.cont += 1
    base = st.session_state.base
    base = base + random.uniform(-0.00003, 0.00003)
    velas = st.session_state.velas
    v = velas[-1]
    v[3] = base
    if base > v[1]:
        v[1] = base
    if base < v[2]:
        v[2] = base
    if st.session_state.cont % 60 == 0:
        velas.append([base,base,base,base])
        velas = velas[-15:]
    st.session_state.velas = velas
    st.session_state.base = base
    o = [x[0] for x in velas]
    h = [x[1] for x in velas]
    l = [x[2] for x in velas]
    c = [x[3] for x in velas]
    fig = go.Figure()
    fig.add_trace(go.Candlestick(x=list(range(15)), open=o, high=h, low=l, close=c))
    fig.update_layout(template="plotly_dark", height=350, xaxis_title="Velas 1 minuto")
    st.subheader(elegido)
    st.plotly_chart(fig, use_container_width=True)
    st.write("Precio en vivo:")
    st.write(round(base,5))
vivo()
if st.button("ANALIZAR"):
    velas = st.session_state.velas
    verdes = 0
    for vv in velas:
        if vv[3] >= vv[0]:
            verdes += 1
    rojas = len(velas) - verdes
    if verdes >= 10:
        st.success("COMPRA AHORA - SI PUEDES ENTRAR")
    elif rojas >= 10:
        st.error("VENTA AHORA - SI PUEDES ENTRAR")
    else:
        st.warning("NO OPERAR - NO ENTRES, ESPERA")
else:
    st.info("Velas moviendose solas. Dale a ANALIZAR para entrar.")
