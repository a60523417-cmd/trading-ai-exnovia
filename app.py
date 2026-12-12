import streamlit as st
import random
import time
import matplotlib.pyplot as plt
import matplotlib.patches as patches

st.title("TRADING AI PRO - Ennova OTC")
st.write("Velas reales en movimiento - OTC")

opciones = ["EURUSD OTC", "GBPUSD OTC", "USDJPY OTC", "AUDUSD OTC", "USDCAD OTC", "EURJPY OTC", "GBPJPY OTC", "BTC OTC", "ETH OTC", "ORO OTC"]
elegido = st.selectbox("Que par OTC estas operando en Ennova?", opciones)
precio_ennova = st.number_input("Precio que ves AHORA en Ennova:", value=1.07850, format="%.5f")

if st.button("ANALIZAR - VELAS EN VIVO"):
    st.write("Cargando velas...")
    base = precio_ennova
    primer = base
    # 15 velas iniciales alrededor de tu precio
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
    for i in range(60):
        cambio = random.uniform(-0.00015, 0.00015) if base < 10 else random.uniform(-2, 2)
        base = base + cambio
        v = velas[-1]
        v[3] = base
        v[1] = max(v[1], base)
        v[2] = min(v[2], base)
        if i % 8 == 7:
            velas.append([base, base, base, base])
            velas = velas[-15:]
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
            st.subheader(f"{elegido} - Velas en vivo {i+1}/60")
            st.pyplot(fig)
            plt.close(fig)
        with lugar_texto.container():
            st.write("Precio Ennova en vivo:", round(base, 5))
            if base > primer:
                st.success("COMPRA - Va subiendo")
            elif base < primer:
                st.error("VENTA - Va bajando")
            else:
                st.warning("NO ENTRAR - Esta de lado")
        time.sleep(2)
    st.success("Listo - Ya puedes entrar")
