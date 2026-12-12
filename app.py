import streamlit as st
import random
import plotly.graph_objects as go
st.title("TRADING AI PRO")
st.write("Velas 1 MINUTO")
bases = ["EUR","GBP","USD","JPY"]
bases2 = ["AUD","CAD","CHF","NZD"]
bases = bases + bases2
opciones = []
for a in bases:
    for b in bases:
        if a != b:
            txt = a + b + " OTC"
            opciones.append(txt)
opciones = opciones + ["BTCUSD OTC"]
opciones = opciones + ["ETHUSD OTC"]
opciones = opciones + ["ORO OTC"]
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
if st.button("MOVER VELA"):
    velas = st.session_state.velas
    base = st.session_state.base
    base = base + random.uniform(-0.00015, 0.00015)
    v = velas[-1]
    v[3] = base
    if base > v[1]:
        v[1] = base
    if base < v[2]:
        v[2] = base
    st.session_state.velas = velas
    st.session_state.base = base
    st.rerun()
velas = st.session_state.velas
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
st.write(round(st.session_state.base, 5))
if st.button("ANALIZAR AHORA"):
    verdes = 0
    for vv in velas:
        if vv[3] >= vv[0]:
            verdes += 1
    rojas = len(velas) - verdes
    total = len(velas)
    pct_verde = int(verdes * 100 / total)
    pct_rojo = int(rojas * 100 / total)
    st.write("Velas verdes:")
    st.write(str(pct_verde) + "%")
    st.write("Velas rojas:")
    st.write(str(pct_rojo) + "%")
    if verdes >= 10:
        conf = 70 + verdes
        if conf > 95:
            conf = 95
        st.write("Confianza COMPRA:")
        st.write(str(conf) + "%")
        st.progress(conf / 100)
        st.success("COMPRA AHORA - " + str(conf) + "%")
    elif rojas >= 10:
        conf = 70 + rojas
        if conf > 95:
            conf = 95
        st.write("Confianza VENTA:")
        st.write(str(conf) + "%")
        st.progress(conf / 100)
        st.error("VENTA AHORA - " + str(conf) + "%")
    else:
        st.write("Confianza:")
        st.write("40%")
        st.progress(0.4)
        st.warning("NO OPERAR - ESPERA - 40%")
else:
    st.info("Dale a MOVER VELA y luego a ANALIZAR AHORA")
