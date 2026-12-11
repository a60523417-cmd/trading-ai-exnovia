import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
import streamlit.components.v1 as components

st.title("TRADING AI PRO - Exnovia")
st.write("Grafico del mercado en vivo + IA")

opciones = {
    "EURUSD": ("EURUSD=X", "OANDA:EURUSD"),
    "GBPUSD": ("GBPUSD=X", "OANDA:GBPUSD"),
    "BTC": ("BTC-USD", "BINANCE:BTCUSDT"),
    "ETH": ("ETH-USD", "BINANCE:ETHUSDT"),
    "ORO": ("GC=F", "OANDA:XAUUSD")
}

elegido = st.selectbox("Donde estas operando?", list(opciones.keys()))
sim_yf, sim_tv = opciones[elegido]

st.subheader(f"Mercado en vivo - {elegido}")

tv_html = f"""
<div id="tv"></div>
<script src="https://s3.tradingview.com/tv.js"></script>
<script>
new TradingView.widget({{
  "width": "100%", "height": 400,
  "symbol": "{sim_tv}",
  "interval": "5",
  "timezone": "America/Bogota",
  "theme": "dark",
  "style": "1",
  "locale": "es",
  "container_id": "tv"
}});
</script>
"""
components.html(tv_html, height=420)

if st.button("ANALIZAR CON IA"):
    d = yf.download(sim_yf, period="1d", interval="5m", progress=False)
    d = d.tail(50)
    d.columns = [c[0] if isinstance(c, tuple) else c for c in d.columns]
    fig = go.Figure(data=[go.Candlestick(x=d.index, open=d['Open'], high=d['High'], low=d['Low'], close=d['Close'], increasing_line_color='green', decreasing_line_color='red')])
    fig.update_layout(title=f"Velas IA - {elegido}", xaxis_rangeslider_visible=False, height=350)
    st.plotly_chart(fig, use_container_width=True)
    c = d['Close'].values.flatten()
    u = float(c[-1]); p = float(c[0])
    st.write("Precio actual:", round(u, 5))
    if u > p:
        st.success("COMPRA - El mercado esta subiendo")
    elif u < p:
        st.error("VENTA - El mercado esta bajando")
    else:
        st.warning("NO ENTRAR - El mercado esta de lado")
