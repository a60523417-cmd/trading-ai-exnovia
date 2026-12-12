import streamlit as st
import random
import plotly.graph_objects as go
st.title("TRADING AI PRO")
st.write("Velas 1 MINUTO - Ritmo broker")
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
opciones = opciones + ["TESLA OTC"]
elegido = st.selectbox("Elige:", opciones)
precio = st.number_input("Pon el precio de Ennova:", value=1.54785)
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
    st.session_state.primer = st.session_state.velas[0][0]
    st.session_state.cont = 0
@st.fragment(run_every=0.5)
def vivo():
    st.session_state.cont += 1
    base = st.session_state.base
    base = base + random.uniform(-0.00015, 0.00015)
