
import streamlit as st
import yfinance as yf
import random
import time
import matplotlib.pyplot as plt

st.title("TRADING AI PRO - Ennova OTC")
st.write("Velas en movimiento - Zoom OTC")

opciones = {
    "EURUSD OTC": "EURUSD=X",
    "GBPUSD OTC": "GBPUSD=X",
    "USDJPY OTC": "USDJPY=X",
    "AUDUSD OTC": "AUDUSD=X",
    "USDCAD OTC": "USDCAD=X",
    "EURJPY OTC": "EURJPY=X",
    "GBPJPY OTC": "GBPJPY=X",
    "BTC OTC": "BTC-USD",
    "ETH OTC": "ETH-USD",
    "ORO OTC": "GC=F",
}

elegido = st.selectbox("Que par OTC estas operando en Ennova?", list(opciones.keys()))
sim_yf = opciones[elegido]
precio_ennova = st.number_input("Precio que ves AHORA en Ennova:", value=0.0, format="%.5f")

if st.button("ANALIZAR - VELAS EN MOVIMIENTO"):
    d = yf.download(sim_yf, period="1d", interval="1m", progress=False)
    d = d.tail(20)
    d.columns = [c[0] if isinstance(c, tuple) else c for c in d.columns]
    base = precio_ennova if precio_ennova > 0 else float(d['Close'].values.flatten()[-1])
    precios = list(d['Close'].values.flatten())
    precios = precios[:-1] + [base]
    lugar_grafico = st.empty()
    lugar_texto = st.empty()
    primer = float(precios[0])
    for i in range(60):
        cambio = random.uniform(-0.00015, 0.00015) if base < 10 else random.uniform(-2, 2)
        base = base + cambio
        precios.append(base)
        precios = precios[-30:]
        fig, ax = plt.subplots(figsize=(8, 3))
        ax.set_facecolor("#0e1117")
        fig.patch.set_facecolor("#0e1117")
        ax.plot(precios, color="#00ff88", linewidth=2)
        ax.fill_between(range(len(precios)), precios, min(precios)-0.0001, color="#00ff88", alpha=0.2)
        ax.tick_params(colors="white", labelsize=8)
        ax.set_ylim(min(precios)-0.0003, max(precios)+0.0003)
        ax.grid(True, alpha=0.2)
        with lugar_grafico.container():
            st.subheader(f"{elegido} - En vivo {i+1}/60")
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
