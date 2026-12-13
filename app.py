
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(
    page_title="DESTINY | TRADING AI PRO",
    page_icon="📈",
    layout="wide"
)

# DISEÑO
st.markdown("""
<style>
.stApp {
    background-color: #080808;
    color: white;
}
h1, h2, h3 {
    color: #D4AF37 !important;
}
.stButton button {
    background: #D4AF37;
    color: black;
    font-weight: bold;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    "<h1 style='text-align:center'>DESTINY</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='text-align:center;color:#D4AF37'>TRADING AI PRO</p>",
    unsafe_allow_html=True
)

# ACTIVOS
activos = [
    "EUR/USD OTC", "EUR/GBP OTC", "EUR/JPY OTC",
    "EUR/CAD OTC", "EUR/AUD OTC", "GBP/USD OTC",
    "GBP/JPY OTC", "USD/JPY OTC", "AUD/USD OTC",
    "USD/CAD OTC", "BTC/USD OTC", "ORO OTC"
]

activo = st.selectbox("SELECCIONA ACTIVO", activos)

st.divider()

# DATOS
st.subheader("FUENTE DE DATOS")

archivo = st.file_uploader(
    "Carga un archivo CSV con velas históricas OHLC",
    type=["csv"]
)

if archivo is not None:
    try:
        df = pd.read_csv(archivo)
        df.columns = [c.strip().lower() for c in df.columns]

        requeridas = ["open", "high", "low", "close"]

        if not all(c in df.columns for c in requeridas):
            st.error(
                "El CSV debe tener columnas: "
                "open, high, low y close."
            )
            st.stop()

        for col in requeridas:
            df[col] = pd.to_numeric(df[col], errors="coerce")

        df = df.dropna(subset=requeridas).reset_index(drop=True)

        if "timestamp" in df.columns:
            df["timestamp"] = pd.to_datetime(
                df["timestamp"], errors="coerce"
            )
            df = df.dropna(subset=["timestamp"])
            df = df.sort_values("timestamp").reset_index(drop=True)
            fechas = df["timestamp"]
        elif "datetime" in df.columns:
            df["datetime"] = pd.to_datetime(
                df["datetime"], errors="coerce"
            )
            df = df.dropna(subset=["datetime"])
            df = df.sort_values("datetime").reset_index(drop=True)
            fechas = df["datetime"]
        else:
            fechas = pd.RangeIndex(len(df))

        if len(df) < 30:
            st.error("Necesitas al menos 30 velas válidas.")
            st.stop()

        fuente = "DATOS HISTÓRICOS CARGADOS"

    except Exception as e:
        st.error(f"Error leyendo el CSV: {e}")
        st.stop()

else:
    st.info(
        "MODO DEMOSTRACIÓN: las velas siguientes son "
        "simuladas, no son precios de Exnova."
    )

    rng = np.random.default_rng(42)
    n = 120

    cambios = rng.normal(0, 0.001, n)
    cierres = 100 + np.cumsum(cambios)
    aperturas = np.r_[100, cierres[:-1]]

    df = pd.DataFrame({
        "open": aperturas,
        "high": np.maximum(aperturas, cierres)
                + rng.uniform(0.0001, 0.0008, n),
        "low": np.minimum(aperturas, cierres)
                - rng.uniform(0.0001, 0.0008, n),
        "close": cierres
    })

    fechas = pd.RangeIndex(len(df))
    fuente = "SIMULACIÓN"

# INDICADORES
df["EMA9"] = df["close"].ewm(span=9, adjust=False).mean()
df["EMA21"] = df["close"].ewm(span=21, adjust=False).mean()

delta = df["close"].diff()
ganancias = delta.clip(lower=0)
perdidas = -delta.clip(upper=0)

media_g = ganancias.ewm(
    alpha=1/14, min_periods=14, adjust=False
).mean()

media_p = perdidas.ewm(
    alpha=1/14, min_periods=14, adjust=False
).mean()

rs = media_g / media_p.replace(0, np.nan)
df["RSI"] = 100 - (100 / (1 + rs))
df["RSI"] = df["RSI"].fillna(50)

ema12 = df["close"].ewm(span=12, adjust=False).mean()
ema26 = df["close"].ewm(span=26, adjust=False).mean()

df["MACD"] = ema12 - ema26
df["SIGNAL"] = df["MACD"].ewm(
    span=9, adjust=False
).mean()

# GRÁFICO PROFESIONAL
fig = make_subplots(
    rows=3,
    cols=1,
    shared_xaxes=True,
    vertical_spacing=0.04,
    row_heights=[0.60, 0.20, 0.20],
    subplot_titles=("VELAS JAPONESAS", "RSI", "MACD")
)

fig.add_trace(
    go.Candlestick(
        x=fechas,
        open=df["open"],
        high=df["high"],
        low=df["low"],
        close=df["close"],
        name="Precio",
        increasing_line_color="#D4AF37",
        decreasing_line_color="#E74C3C"
    ),
    row=1, col=1
)

fig.add_trace(
    go.Scatter(
        x=fechas, y=df["EMA9"],
        name="EMA 9", line=dict(color="#00C8FF")
    ),
    row=1, col=1
)

fig.add_trace(
    go.Scatter(
        x=fechas, y=df["EMA21"],
        name="EMA 21", line=dict(color="#FF9800")
    ),
    row=1, col=1
)

fig.add_trace(
    go.Scatter(
        x=fechas, y=df["RSI"],
        name="RSI", line=dict(color="#B388FF")
    ),
    row=2, col=1
)

fig.add_trace(
    go.Scatter(
        x=fechas, y=df["MACD"],
        name="MACD", line=dict(color="#00C8FF")
    ),
    row=3, col=1
)

fig.add_trace(
    go.Scatter(
        x=fechas, y=df["SIGNAL"],
        name="Señal MACD",
        line=dict(color="#FF9800")
    ),
    row=3, col=1
)

fig.add_hline(y=70, line_dash="dash", line_color="red", row=2)
fig.add_hline(y=30, line_dash="dash", line_color="green", row=2)

fig.update_layout(
    height=750,
    template="plotly_dark",
    paper_bgcolor="#080808",
    plot_bgcolor="#080808",
    font=dict(color="white"),
    xaxis_rangeslider_visible=False,
    legend=dict(orientation="h"),
    margin=dict(l=10, r=10, t=50, b=10)
)

st.plotly_chart(fig, use_container_width=True)

# PRECIO
ultimo = df.iloc[-1]

st.subheader("PANEL DE MERCADO")

c1, c2, c3 = st.columns(3)

c1.metric("PRECIO", f"{ultimo['close']:.5f}")
c2.metric("RSI", f"{ultimo['RSI']:.2f}")
c3.metric("MACD", f"{ultimo['MACD']:.6f}")

st.caption(f"Activo: {activo} | Fuente: {fuente}")

# MOTOR DE ANÁLISIS
st.subheader("INTELIGENCIA DE MERCADO")

if st.button("ANALIZAR MERCADO"):

    compra = (
        ultimo["EMA9"] > ultimo["EMA21"]
        and ultimo["RSI"] > 50
        and ultimo["RSI"] < 70
        and ultimo["MACD"] > ultimo["SIGNAL"]
    )

    venta = (
        ultimo["EMA9"] < ultimo["EMA21"]
        and ultimo["RSI"] < 50
        and ultimo["RSI"] > 30
        and ultimo["MACD"] < ultimo["SIGNAL"]
    )

    if compra:
        senal = "COMPRA"
        explicacion = "Tendencia alcista y confirmación de indicadores."

    elif venta:
        senal = "VENTA"
        explicacion = "Tendencia bajista y confirmación de indicadores."

    else:
        senal = "NO OPERAR"
        explicacion = "Los indicadores no presentan una confirmación suficiente."

    st.session_state["ultima_senal"] = {
        "activo": activo,
        "senal": senal,
        "precio": float(ultimo["close"]),
        "fuente": fuente
    }

    if "historial" not in st.session_state:
        st.session_state.historial = []

    st.session_state.historial.insert(
        0,
        st.session_state["ultima_senal"].copy()
    )

    st.session_state.historial = st.session_state.historial[:20]

    st.session_state["explicacion"] = explicacion

if "ultima_senal" in st.session_state:

    resultado = st.session_state["ultima_senal"]

    st.markdown(f"## {resultado['senal']}")
    st.write(st.session_state["explicacion"])
    st.write(f"Activo: {resultado['activo']}")
    st.write(f"Precio analizado: {resultado['precio']:.5f}")
    st.write(f"Fuente: {resultado['fuente']}")

    if resultado["fuente"] == "SIMULACIÓN":
        st.warning("Esta señal procede de datos simulados.")

# HISTORIAL
st.divider()
st.subheader("HISTORIAL DE SEÑALES")

for registro in st.session_state.get("historial", []):
    st.write(
        f"{registro['activo']} | "
        f"{registro['senal']} | "
        f"{registro['precio']:.5f}"
    )

if not st.session_state.get("historial"):
    st.write("Todavía no hay señales.")

st.caption(
    "DESTINY TRADING AI PRO | Herramienta experimental. "
    "Las señales no garantizan resultados."
)
