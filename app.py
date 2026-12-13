import streamlit as st
import random
import pandas as pd
import time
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
if "texto" not in st.session_state:
    st.session_state.texto = "Dale a ANALIZAR cuando quieras."
if "verdes" not in st.session_state:
    st.session_state.verdes = 0
if "rojas" not in st.session_state:
    st.session_state.rojas = 0
st.subheader(elegido)
st.write("Precio:")
st.write(round(st.session_state.base, 5))
datos = pd.DataFrame({"Precio": st.session_state.velas})
st.line_chart(datos, height=300)
if st.button("ACTUALIZAR GRAFICA"):
    base = st.session_state.base
    base = base + random.uniform(-0.0004, 0.0004)
    velas = st.session_state.velas
    velas.append(round(base, 5))
    velas = velas[-30:]
    st.session_state.velas = velas
    st.session_state.base = base
    st.rerun()
if st.button("ANALIZAR AHORA"):
    velas = st.session_state.velas
    verdes = 0
    for i in range(1, len(velas)):
        if velas[i] >= velas[i-1]:
            verdes += 1
    rojas = len(velas) - 1 - verdes
    st.session_state.verdes = verdes
    st.session_state.rojas = rojas
    if verdes >= 18:
        st.session_state.texto = "COMPRA AHORA - 85%"
    elif rojas >= 18:
        st.session_state.texto = "VENTA AHORA - 85%"
    elif verdes > rojas:
        st.session_state.texto = "COMPRA - 60%"
    elif rojas > verdes:
        st.session_state.texto = "VENTA - 60%"
    else:
        st.session_state.texto = "NO OPERAR - 40%"
st.write("Resultado:")
st.write(st.session_state.texto)
st.write("Verdes:")
st.write(st.session_state.verdes)
st.write("Rojas:")
st.write(st.session_state.rojas)
if st.session_state.texto.startswith("COMPRA"):
    st.success(st.session_state.texto)
elif st.session_state.texto.startswith("VENTA"):
    st.error(st.session_state.texto)
else:
    st.info(st.session_state.texto)
st.write("Si quieres que se mueva sola, dale varias veces a ACTUALIZAR GRAFICA")
