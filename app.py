import streamlit as st
import random
import plotly.graph_objects as go
st.title("TRADING AI PRO")
st.write("Velas 1 MINUTO - Solas")
bases = ["EUR","GBP","USD","JPY"]
bases2 = ["AUD","CAD","CHF","NZD"]
bases3 = ["MXN","ZAR","BRL","PLN"]
bases = bases + bases2 + bases3
opciones = []
for a in bases:
    for b in bases:
        if a != b:
            txt = a + b + " OTC"
            opciones.append(txt)
opciones.append("BTCUSD OTC")
opciones.append("ETHUSD OTC")
opciones.append("ORO OTC")
opciones.append("TESLA OTC")
elegido = st.selectbox("Elige:", opciones)
precio = st.number_input("Precio Ennova:", value=1.54785)
if "velas" not in st.session_state:
    st.session_state.velas = []
    p = precio - 0.001
    for i in range(15):
        o = p
        c = o + random.uniform(-0.0004, 0.0004)
        h = max(o, c) + 0.0001
        l = min(o, c) - 0.0001
        st.session_state.velas.append([o, h, l, c])
        p = c
    st.session_state.base = p
    st.session_state.cont = 0
@st.fragment(run_every=1)
def vivo():
    st.session_state.cont += 1
    base = st.session_state.base
    base = base + random.uniform(-0.00015, 0.00015)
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
    o = [x[0] for x in velas]
    h = [x[1] for x in velas]
    l = [x[2] for x in velas]
    c = [x[3] for x in velas]
    fig = go.Figure()
    fig.add_trace(go.Candlestick(x=list(range(15)), open=o, high=h, low=l, close=c))
    fig.update_layout(template="plotly_dark", height=350)
    st.subheader(elegido)
    st.plotly_chart(fig, use_container_width=True)
    st.write("Precio:")
    st.write(round(base, 5))
vivo()
if st.button("ANALIZAR AHORA"):
    velas = st.session_state.velas
    verdes = 0
    for vv in velas:
        if vv[3] >= vv[0]:
            verdes += 1
    rojas = len(velas) - verdes
    pct_verde = int(verdes * 100 / len(velas))
    pct_rojo = int(rojas * 100 / len(velas))
    st.write("Verdes:")
    st.write(pct_verde)
    st.write("Rojas:")
    st.write(pct_rojo)
    if verdes >= 9:
        st.write("Confianza: 85%")
        st.progress(0.85)
        st.success("COMPRA AHORA - 85%")
    elif rojas >= 9:
        st.write("Confianza: 85%")
        st.progress(0.85)
        st.error("VENTA AHORA - 85%")
    elif verdes > rojas:
        st.write("Confianza: 60%")
        st.progress(0.6)
        st.success("COMPRA - 60%")
    elif rojas > verdes:
        st.write("Confianza: 60%")
        st.progress(0.6)
        st.error("VENTA - 60%")
    else:
        st.write("Confianza: 40%")
        st.progress(0.4)
        st.warning("NO OPERAR - 40%")
else:
    st.info("Velas solas. Dale a ANALIZAR cuando quieras.")
