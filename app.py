import streamlit as st
import random
import matplotlib.pyplot as plt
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
    for i in range(15):
        o = p
        c = o + random.uniform(-0.0004, 0.0004)
        h = max(o, c) + 0.0001
        l = min(o, c) - 0.0001
        st.session_state.velas.append([o, h, l, c])
        p = c
    st.session_state.base = p
    st.session_state.cont = 0
if "texto" not in st.session_state:
    st.session_state.texto = "Dale a ANALIZAR cuando quieras."
if "verdes" not in st.session_state:
    st.session_state.verdes = 0
if "rojas" not in st.session_state:
    st.session_state.rojas = 0
mover = st.checkbox("MOVER SOLAS", value=True)
st.subheader(elegido)
st.write("Precio:")
st.write(round(st.session_state.base, 5))
fig, ax = plt.subplots(figsize=(8, 4))
ax.set_facecolor("black")
fig.patch.set_facecolor("black")
ax.tick_params(colors="white")
velas = st.session_state.velas
for i, v in enumerate(velas):
    o = v[0]
    h = v[1]
    l = v[2]
    c = v[3]
    if c >= o:
        color = "green"
    else:
        color = "red"
    ax.plot([i, i], [l, h], color=color, linewidth=1)
    ax.add_patch(plt.Rectangle((i-0.3, min(o, c)), 0.6, abs(c-o)+0.00001, color=color))
ax.set_xlim(-1, 16)
st.pyplot(fig)
if st.button("ANALIZAR AHORA"):
    velas = st.session_state.velas
    verdes = 0
    for vv in velas:
        if vv[3] >= vv[0]:
            verdes += 1
    rojas = len(velas) - verdes
    st.session_state.verdes = verdes
    st.session_state.rojas = rojas
    if verdes >= 9:
        st.session_state.texto = "COMPRA AHORA - 85%"
    elif rojas >= 9:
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
if mover:
    st.write("Moviendose solas... quita el chulo para analizar tranquilo")
    base = st.session_state.base
    base = base + random.uniform(-0.00015, 0.00015)
    velas = st.session_state.velas
    velas[-1][3] = base
    if base > velas[-1][1]:
        velas[-1][1] = base
    if base < velas[-1][2]:
        velas[-1][2] = base
    st.session_state.cont += 1
    if st.session_state.cont % 30 == 0:
        velas.append([base, base, base, base])
        velas = velas[-15:]
    st.session_state.velas = velas
    st.session_state.base = base
    time.sleep(1)
    st.rerun()
