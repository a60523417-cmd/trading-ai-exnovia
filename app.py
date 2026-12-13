import streamlit as st
import random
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
precio = st.number_input("Precio Exnova:", value=1.54785)
if "velas" not in st.session_state:
    st.session_state.velas = []
    p = precio - 0.001
    for i in range(15):
        o = p
        c = o + random.uniform(-0.0004, 0.0004)
        st.session_state.velas.append(c)
        p = c
    st.session_state.base = p
    st.session_state.cont = 0
@st.fragment(run_every=1)
def vivo():
    st.session_state.cont += 1
    base = st.session_state.base
    base = base + random.uniform(-0.00015, 0.00015)
    velas = st.session_state.velas
    velas.append(base)
    velas = velas[-30:]
    st.session_state.velas = velas
    st.session_state.base = base
    st.subheader(elegido)
    st.line_chart(velas)
    st.write("Precio:")
    st.write(round(base, 5))
vivo()
if st.button("ANALIZAR AHORA"):
    velas = st.session_state.velas
    verdes = 0
    for i in range(1, len(velas)):
        if velas[i] >= velas[i-1]:
            verdes += 1
    rojas = len(velas) - 1 - verdes
    st.write("Verdes:")
    st.write(verdes)
    st.write("Rojas:")
    st.write(rojas)
    if verdes >= 18:
        st.write("Confianza: 85%")
        st.progress(0.85)
        st.success("COMPRA AHORA - 85%")
    elif rojas >= 18:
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
    st.info("Grafica moviendose sola. Dale a ANALIZAR cuando quieras.")
