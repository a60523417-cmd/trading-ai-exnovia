import streamlit as st
import yfinance as yf
import streamlit.components.v1 as components

st.title("TRADING AI PRO - Ennova OTC")
st.write("Sincronizado con Ennova - Mercado OTC")

opciones = {
    "EURUSD OTC": ("EURUSD=X", "OANDA:EURUSD"),
    "GBPUSD OTC": ("GBPUSD=X", "OANDA:GBPUSD"),
    "USDJPY OTC": ("USDJPY=X", "OANDA:USDJPY"),
    "AUDUSD OTC": ("AUDUSD=X", "OANDA:AUDUSD"),
    "USDCAD OTC": ("USDCAD=X", "OANDA:USDCAD"),
    "EURJPY OTC": ("EURJPY=X", "OANDA:EURJPY"),
    "GBPJPY OTC": ("GBPJPY=X", "OANDA:GBPJPY"),
    "BTC OTC": ("BTC-USD", "BINANCE:BTCUSDT"),
    "ETH OTC": ("ETH-USD", "BINANCE:ETHUSDT"),
    "ORO OTC": ("GC=F", "OANDA:XAUUSD"),
}

elegido = st.selectbox("Que par OTC estas operando en Ennova?", list(opciones.keys()))
sim_yf, sim_tv = opciones[elegido]

st.subheader(f"Grafico referencia - {elegido}")

tv_url = f"https://s.tradingview.com/widgetembed/?frameElementId=tradingview&symbol={sim_tv}&interval=1&hidesidetoolbar=1&hidetoptoolbar=1&symboledit=1&saveimage=1&toolbarbg=f1f3f6&studies=[]&theme=dark&style=1&timezone=America%2FBogota&withdateranges=1&showpopupbutton=1&locale=es"
components.iframe(tv_url, height=400)

st.write("---")
st.subheader("Sincronizar con Ennova")
precio_ennova = st.number_input("Escribe el precio que ves AHORA en Ennova:", value=0.0, format="%.5f")
st.caption("Ejemplo: si en Ennova EURUSD esta en 1.07850, escribes 1.07850")

if st.button("ANALIZAR CON IA - OTC"):
    d = yf.download(sim_yf, period="1d", interval="1m", progress=False)
    d = d.tail(50)
    d.columns = [c[0] if isinstance(c, tuple) else c for c in d.columns]
    st.subheader(f"Analisis IA OTC - {elegido}")
    st.line_chart(d['Close'])
    c = d['Close'].values.flatten()
    precio_real = float(c[-1])
    precio_final = precio_ennova if precio_ennova > 0 else precio_real
    st.write("Precio Ennova:", precio_final)
    st.write("Precio Referencia:", round(precio_real, 5))
    primer = float(c[0])
    if precio_final > primer:
        st.success("COMPRA en Ennova OTC - Va subiendo")
    elif precio_final < primer:
        st.error("VENTA en Ennova OTC - Va bajando")
    else:
        st.warning("NO ENTRAR - Esta de lado")
    st.caption("OTC de Ennova sigue al mercado real, pero Ennova mueve el precio. Por eso usamos tu precio de Ennova para la señal.")
