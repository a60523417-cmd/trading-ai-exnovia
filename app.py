import streamlit as st
import random
import plotly.graph_objects as go
st.title("TRADING AI PRO - Ennova OTC")
st.write("Velas 1 MINUTO - Solas - 120+ OTC")
bases = ["EUR","GBP","USD","JPY"]
bases2 = ["AUD","CAD","CHF","NZD"]
bases3 = ["MXN","ZAR","BRL","PLN"]
bases4 = ["SEK","NOK","DKK","SGD"]
bases = bases + bases2 + bases3 + bases4
opciones = []
for a in bases:
    for b in bases:
        if a != b:
            txt = a + b + " OTC"
            opciones.append(txt)
opciones = opciones + ["BTCUSD OTC"]
opciones = opciones + ["ETHUSD OTC"]
opciones = opciones + ["SOLUSD OTC"]
opciones = opciones + ["DOGEUSD OTC"]
opciones = opciones + ["XRPUSD OTC"]
opciones = opciones + ["LTCUSD OTC"]
opciones = opciones + ["ADAUSD OTC"]
opciones = opciones + ["BNBUSD OTC"]
opciones = opciones + ["ORO OTC"]
opciones = opciones + ["PLATA OTC"]
opciones = opciones + ["PETROLEO OTC"]
opciones = opciones + ["US30 OTC"]
opciones = opciones + ["US100 OTC"]
opciones = opciones + ["US500 OTC"]
opciones = opciones + ["GER30 OTC"]
opciones = opciones + 
