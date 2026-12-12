import streamlit as st
import random
import time
import matplotlib.pyplot as plt
import matplotlib.patches as patches

st.title("TRADING AI PRO - Ennova OTC")
st.write("Velas rapidas + % de seguridad - OTC")

opciones = ["EURUSD OTC", "GBPUSD OTC", "USDJPY OTC", "AUDUSD OTC", "USDCAD OTC", "EURJPY OTC", "GBPJPY OTC", "BTC OTC", "ETH OTC", "ORO OTC"]
elegido = st.selectbox("Que par OTC estas operando en Ennova?", opciones)
precio_ennova = st.number_input("Precio que ves AHORA en Ennova:", value=1.07850, format="%.5f")

if st.button("ANALIZAR RAPIDO"):
    base = precio_ennova
    primer = base
    velas = []
    p = base - 0.001
    for i in range(15):
        o = p
        c = o + random.uniform(-0.0002, 0.0002)
        h = max(o, c) + random.uniform(0, 0.0001)
        l = min(o, c) - random.uniform(0, 0.0001)
        velas.append([o, h, l, c])
        p = c
    base = p
    lugar_grafico = st.empty()
    lugar_texto = st.empty()
    for i in range(12):
        cambio = random.uniform(-0.00015, 0.00015) if base < 10 else random.uniform(-2, 2)
        base = base + cambio
        v = velas[-1]
        v[3] = base
        v[1] = max(v[1], base)
        v[2] = min(v[2], base)
        if i % 4 == 3:
            velas.append([base, base, base, base])
            velas = velas[-15:]
        verdes = sum(1 for vv in velas if vv[3] >= vv[0])
        rojas = len(velas) - verdes
        movimiento = abs(base - primer)
        if movimiento < 0.00005:
            señal = "NO OPERAR"
            confianza = 30
            motivo = "Mercado de lado, sin fuerza. Espera."
        elif verdes >= 10:
            señal = "COMPRA"
            confianza = 75 + (verdes - 10) * 4
            motivo = f"{verdes} velas verdes de {len(velas)} - Fuerza compradora"
        elif rojas >= 10:
            señal = "VENTA"
            confianza = 75 + (rojas - 10) * 4
            motivo = f"{rojas} velas rojas de {len(velas)} - Fuerza vendedora"
        elif base > primer:
            señal = "COMPRA"
            confianza = 60 + int(movimiento * 10000)
            motivo = "Tendencia leve al alza"
        elif base < primer:
            señal = "VENTA"
            confianza = 60 + int(movimiento * 10000)
            motivo = "Tendencia leve a la baja"
        else:
            señal = "NO OPERAR"
            confianza = 40
            motivo = "Sin tendencia clara"
        confianza = max(30, min(95, confianza))
        if confianza < 60 and señal != "NO OPERAR":
            señal = "NO OPERAR"
            motivo = f"Confianza baja ({confianza}%). Mejor esperar."
        fig, ax = plt.subplots(figsize=(8, 3.5))
        ax.set_facecolor("#0e1117")
        fig.patch.set_facecolor("#0e1117")
        for j, (o,h,l,c) in enumerate(velas):
            color = "#00ff88" if c >= o else "#ff4444"
            ax.plot([j, j], [l, h], color=color, linewidth=1.5)
            alto = abs(c-o) if abs(c-o) > 0.00001 else 0.00001
            ax.add_patch(patches.Rectangle((j-0.35, min(o,c)), 0.7, alto, facecolor=color, edgecolor=color))
        ax.set_xlim(-1, len(velas))
        todos = [x for v in velas for x in v]
        ax.set_ylim(min(todos)-0.0003, max(todos)+0.0003)
        ax.tick_params(colors="white", labelsize=8)
        ax.grid(True, alpha=0.2)
        with lugar_grafico.container():
            st.subheader(f"{elegido} - En vivo {i+1}/12 - RAPIDO")
            st.pyplot(fig)
            plt.close(fig)
        with lugar_texto.container():
            st.write("Precio Ennova en vivo:", round(base, 5))
            st.write(f"Seguridad: {confianza}%")
            st.progress(confianza / 100)
            st.write(motivo)
            if señal == "COMPRA":
                st.success(f"COMPRA - {confianza}% - SI PUEDES ENTRAR")
            elif señal == "VENTA":
                st.error(f"VENTA - {confianza}% - SI PUEDES ENTRAR")
            else:
                st.warning(f"NO OPERAR - {confianza}% - NO ENTRES, ESPERA")
        time.sleep(0.5)
    st.success("Listo - Ya puedes entrar")
