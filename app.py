import streamlit as st
import random
import pandas as pd
st.title("TRADING AI PRO")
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
precio = st.number_input("Precio Exnova:", value=1.54785)
if "velas" not in st.session_state:
    st.session_state.velas = []
    p = precio
    for i in range(30):
        p = p + random.uniform(-0.0004, 0.0004)
        st.session_state.velas.append(round(p, 5))
    st.session_state.base = p
if "cont" not in st.session_state:
    st.session_state.cont = 0
if "texto" not in st.session_state:
    st.session_state.texto = "Dale a ANALIZAR cuando quieras."
@st.fragment(run_every=1)
