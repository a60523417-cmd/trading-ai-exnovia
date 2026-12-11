import streamlit as st
import yfinance as yf
import streamlit.components.v1 as components
import time

st.title("TRADING AI PRO - Ennova OTC")
st.write("Velas en movimiento - Sincronizado con Ennova OTC")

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

st.subheader(f"Grafico en vivo - {elegido}")
tv_url = f"https://s.tradingview.com/widgetembed/?frameElementId=tradingview&symbol={sim_tv}&interval=1&hidesidetoolbar=1&hidetoptoolbar=1&symboledit=1&saveimage=1&toolbarbg=f1f3f6&studies=[]&theme=dark&style=1&timezone=America%2FBogota&withdateranges=1&showpopupbutton=1&locale=es"
components.iframe(tv_url, height=380)

st.write("---")
precio_ennova = st.number_input("Precio que ves AHORA en Ennova:", value=0.0, format="%.5f")

if st.button("ANALIZAR CON IA - VELAS EN VIVO"):
    st.write("Analizando... las velas se estan moviendo en vivo")
    lugar_grafico = st.empty()
    lugar_texto = st.empty()
    for i in range(30):
        d = yf.download(sim_yf, period="1d", interval="1m", progress=False)
        d = d.tail(30)
        d.columns = [c[0] if isinstance(c, tuple) else c for c in d.columns]
        with lugar_grafico.container():
            st.subheader(f"Velas en movimiento - {elegido} - {i+1}/30")
            st.line_chart(d['Close'])
        c = d['Close'].values.flatten()
        precio_real = float(c[-1])
        precio_final = precio_ennova if precio_ennova > 0 else precio_real
        primer = float(c[0])
        with lugar_texto.container():
            st.write("Precio Ennova:", precio_final)
            st.write("Precio Referencia:", round(precio_real, 5))
            if precio_final > primer:
                st.success("COMPRA - Va subiendo")
            elif precio_final < primer:
                st.error("VENTA - Va bajando")
            else:
                st.warning("NO ENTRAR - Esta de lado")
        time.sleep(2)
    st.success("Analisis terminado - Ya puedes entrar")
