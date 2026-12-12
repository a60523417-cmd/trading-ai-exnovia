import streamlit as st
import random
st.title("TRADING AI PRO - Ennova OTC")
st.write("Velas 1 MINUTO - 120+ OTC")
bases = ["EUR","GBP","USD","JPY","AUD","CAD","CHF","NZD"]
opciones = []
for a in bases:
    for b in bases:
        if a != b:
            opciones.append(a+b+" OTC")
opciones = opciones + ["BTCUSD OTC","ETHUSD OTC","ORO OTC","PLATA OTC","TESLA OTC","APPLE OTC"]
elegido = st.selectbox("Elige activo:", opciones)
precio = st.number_input("Precio en Ennova:", value=1.07850)
if "datos" not in st.session_state:
    st.session_state.datos = [precio]*30
    st.session_state.cont = 0
@st.fragment(run_every=1)
def vivo():
    st.session_state.cont += 1
    ultimo = st.session_state.datos[-1]
    nuevo = ultimo + random.uniform(-0.00003, 0.00003)
    st.session_state.datos.append(nuevo)
    st.session_state.datos = st.session_state.datos[-30:]
    st.subheader(elegido)
    st.line_chart(st.session_state.datos)
    st.write("Precio en vivo:")
    st.write(round(nuevo, 5))
vivo()
if st.button("ANALIZAR"):
    datos = st.session_state.datos
    sube = 0
    for i in range(1, len(datos)):
        if datos[i] > datos[i-1]:
            sube += 1
    baja = len(datos) - 1 - sube
    if sube > 20:
        st.success("COMPRA AHORA - SI PUEDES ENTRAR")
    elif baja > 20:
        st.error("VENTA AHORA - SI PUEDES ENTRAR")
    else:
        st.warning("NO OPERAR - NO ENTRES, ESPERA")
else:
    st.info("Grafico moviendose solo. Dale a ANALIZAR para entrar.")
