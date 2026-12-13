
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

# ==================================
# TRADING AI PRO 2.0
# ==================================

st.set_page_config(
    page_title="TRADING AI PRO",
    page_icon="📈",
    layout="wide"
)

st.title("🚀 TRADING AI PRO 2.0")
st.caption("Analizador técnico de mercados OTC")

# ==================================
# ACTIVOS
# ==================================

bases = [
    "EUR", "GBP", "USD", "JPY",
    "AUD", "CAD", "CHF", "NZD",
    "MXN", "ZAR", "BRL", "PLN"
]

activos = []

for a in bases:
    for b in bases:
        if a != b:
            activos.append(f"{a}{b} OTC")

activos += [
    "BTCUSD OTC",
    "ETHUSD OTC",
    "ORO OTC",
    "TESLA OTC"
]

activo = st.selectbox("Selecciona el activo", activos)

temporalidad = st.selectbox(
    "Temporalidad",
    ["1 minuto", "5 minutos", "15 minutos"]
)

st.divider()

# ==================================
# DATOS REALES OHLC
# ==================================

st.subheader("📊 Datos del mercado")

st.info(
    "Carga un archivo CSV con cotizaciones OHLC "
    "obtenidas de una fuente autorizada. "
    "No se generan precios ficticios."
)

archivo = st.file_uploader(
    "Cargar datos históricos CSV",
    type=["csv"]
)

def cargar_datos(archivo):
    df = pd.read_csv(archivo)

    # Normalizar nombres
    df.columns = [
        str(c).strip().lower()
        for c in df.columns
    ]

    # Reconocer nombres alternativos
    equivalencias = {
        "date": "time",
        "datetime": "time",
        "timestamp": "time",
        "fecha": "time",
        "hora": "time",
        "apertura": "open",
        "máximo": "high",
        "maximo": "high",
        "mínimo": "low",
        "minimo": "low",
        "cierre": "close"
    }

    df = df.rename(columns=equivalencias)

    requeridas = [
        "time", "open", "high", "low", "close"
    ]

    if not all(c in df.columns for c in requeridas):
        raise ValueError(
            "El CSV debe contener: "
            "time, open, high, low, close"
        )

    df["time"] = pd.to_datetime(
        df["time"], errors="coerce"
    )

    for c in ["open", "high", "low", "close"]:
        df[c] = pd.to_numeric(
            df[c], errors="coerce"
        )

    df = df.dropna(subset=requeridas)
    df = df.sort_values("time")
    df = df.drop_duplicates(subset="time")
    df = df.reset_index(drop=True)

    if len(df) < 25:
        raise ValueError(
            "Necesitas al menos 25 velas."
        )

    if (
        (df["high"] < df[["open", "close"]].max(axis=1)).any()
        or
        (df["low"] > df[["open", "close"]].min(axis=1)).any()
        or
        (df["high"] < df["low"]).any()
    ):
        raise ValueError("Los datos OHLC son inconsistentes.")

    return df


# ==================================
# INDICADORES
# ==================================

def calcular_indicadores(df):

    df = df.copy()

    df["EMA9"] = df["close"].ewm(
        span=9, adjust=False
    ).mean()

    df["EMA21"] = df["close"].ewm(
        span=21, adjust=False
    ).mean()

    cambio = df["close"].diff()

    ganancias = cambio.clip(lower=0)
    perdidas = -cambio.clip(upper=0)

    media_ganancia = ganancias.ewm(
        alpha=1/14, adjust=False
    ).mean()

    media_perdida = perdidas.ewm(
        alpha=1/14, adjust=False
    ).mean()

    rs = media_ganancia / media_perdida.replace(0, np.nan)

    df["RSI"] = 100 - (100 / (1 + rs))

    df["RSI"] = df["RSI"].fillna(50)

    return df


# ==================================
# GRAFICO
# ==================================

def mostrar_grafico(df):

    fig = go.Figure()

    fig.add_trace(go.Candlestick(
        x=df["time"],
        open=df["open"],
        high=df["high"],
        low=df["low"],
        close=df["close"],
        name="Velas japonesas",
        increasing_line_color="#00c853",
        decreasing_line_color="#ff1744"
    ))

    fig.add_trace(go.Scatter(
        x=df["time"],
        y=df["EMA9"],
        name="EMA 9",
        line=dict(color="yellow", width=1.5)
    ))

    fig.add_trace(go.Scatter(
        x=df["time"],
        y=df["EMA21"],
        name="EMA 21",
        line=dict(color="cyan", width=1.5)
    ))

    fig.update_layout(
        title=activo,
        template="plotly_dark",
        height=550,
        xaxis_rangeslider_visible=False,
        yaxis_title="Precio",
        xaxis_title="Tiempo"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ==================================
# ANALISIS TECNICO
# ==================================

def analizar(df):

    ultima = df.iloc[-1]
    anterior = df.iloc[-2]

    ema9 = ultima["EMA9"]
    ema21 = ultima["EMA21"]
    rsi = ultima["RSI"]

    st.subheader("🧠 Análisis técnico")

    if ema9 > ema21:
        tendencia = "ALCISTA"
        st.success("Tendencia: ALCISTA")
    elif ema9 < ema21:
        tendencia = "BAJISTA"
        st.error("Tendencia: BAJISTA")
    else:
        tendencia = "LATERAL"
        st.info("Tendencia: LATERAL")

    st.metric(
        "RSI (14)",
        round(rsi, 2)
    )

    if rsi >= 70:
        st.warning("RSI: posible sobrecompra")
    elif rsi <= 30:
        st.warning("RSI: posible sobreventa")
    else:
        st.info("RSI: zona intermedia")

    # Ruptura de máximos y mínimos anteriores
    if len(df) >= 21:

        resistencia = df["high"].iloc[-21:-1].max()
        soporte = df["low"].iloc[-21:-1].min()

        if ultima["close"] > resistencia:
            st.success("Posible rompimiento alcista")
        elif ultima["close"] < soporte:
            st.warning("Posible rompimiento bajista")
        else:
            st.info("Sin rompimiento confirmado")

    st.write("Último precio:", ultima["close"])
    st.write("Apertura:", ultima["open"])
    st.write("Máximo:", ultima["high"])
    st.write("Mínimo:", ultima["low"])

    st.caption(
        "El análisis es técnico y educativo. "
        "No garantiza resultados ni constituye una señal "
        "de compra o venta."
    )


# ==================================
# EJECUCION
# ==================================

if archivo is not None:

    try:

        df = cargar_datos(archivo)

        df = calcular_indicadores(df)

        st.success(
            f"Datos cargados correctamente: {len(df)} velas"
        )

        mostrar_grafico(df)

        analizar(df)

        st.subheader("📈 Estadísticas")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Velas verdes",
            int((df["close"] > df["open"]).sum())
        )

        col2.metric(
            "Velas rojas",
            int((df["close"] < df["open"]).sum())
        )

        col3.metric(
            "Precio actual",
            round(df["close"].iloc[-1], 6)
        )

    except Exception as e:

        st.error(f"Error en los datos: {e}")

else:

    st.warning(
        "Esperando datos OHLC. "
        "No se mostrarán velas inventadas."
    )

st.divider()

st.caption(
    "TRADING AI PRO 2.0 | Analizador técnico "
    "| Datos verificables"
)
