import streamlit as st
import yfinance as yf

st.title("TRADING AI PRO - Exnovia")
st.write("Tu IA independiente")

par = st.selectbox("Elige activo", ["EURUSD=X", "GBPUSD=X", "BTC-USD", "ETH-USD", "GC=F"])

if st.button("ANALIZAR"):
    d = yf.download(par, period="1d", interval="1m", progress=False)
    c = d.tail(10)['Close'].values.flatten()
    r = max(c) - min(c)
    u = c[-1]
    p = c[0]
    st.write("Precio:", u)
    st.write("Rango:", r)
    if r > 0.0010:
        st.error("NO ENTRAR - VOLATIL")
    elif u > p:
        st.success("COMPRA")
    elif u < p:
        st.error("VENTA")
    else:
        st.warning("NO ENTRAR - DE LADO")
