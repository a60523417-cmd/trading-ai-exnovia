import streamlit as st
import random
import plotly.graph_objects as go
st.title("TRADING AI PRO - Ennova OTC")
st.write("Velas 1 MINUTO - Ritmo del broker - 120+ OTC")
bases = ["EUR","GBP","USD","JPY","AUD","CAD","CHF","NZD","MXN","ZAR","BRL","PLN","SEK","NOK","DKK","SGD","HKD","TRY"]
opciones = []
for a in bases:
    for b in bases:
        if a != b:
            opciones.append(a+b+" OTC")
opciones = sorted(list(set(opciones)))[:110]
opciones = opciones + ["BTCUSD OTC","ETHUSD OTC","SOLUSD OTC","DOGEUSD OTC","XRPUSD OTC","LTCUSD OTC","ADAUSD OTC","BNBUSD OTC","ORO OTC","PLATA OTC","PETROLEO OTC","GAS OTC","COBRE OTC","US30 OTC","US100 OTC","US500 OTC","UK100 OTC","GER30 OTC","TESLA OTC","APPLE OTC","AMAZON OTC","GOOGLE OTC","META OTC","NVIDIA OTC"]
elegido = st.selectbox("Elige tu activo OTC (120+):", opciones)
precio = st.number_input("Precio que ves AHORA en Ennova:", value=1.07850, format="%.5f")
if "velas" not in st.session_state or st.session_state.get("par") != elegido:
    st.session_state.velas =
