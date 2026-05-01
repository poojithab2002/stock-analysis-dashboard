import streamlit as st
from datetime import datetime

from modules.data_loader import load_price_data
from modules.preprocess import compute_moving_averages
from modules.charts import (
    price_chart_single,
    trend_chart_single,
    daily_returns_chart,
    volatility_chart,
    price_chart_multi,
    correlation_heatmap,
)
from modules.forecasting import make_forecast_df, plot_forecast
from modules.utils import show_info_box


# -------------------------------------------------------------------
# PAGE SETUP
# -------------------------------------------------------------------
st.set_page_config(page_title="Stock Analysis Dashboard", layout="wide")

st.title("📊 Stock Analysis & Forecasting Dashboard")
st.write(
    """
Use the filters on the left to choose tickers, analysis options, and time range.  
Click **Apply Filters** to generate charts.
"""
)

# Session state keys
for key, default in [
    ("data", None),
    ("tickers", []),
    ("enable_multi", False),
    ("years", 3),
]:
    if key not in st.session_state:
        st.session_state[key] = default


# -------------------------------------------------------------------
# SIDEBAR FILTERS
# -------------------------------------------------------------------
with st.sidebar:
    st.header("🎛 Filters")

    enable_multi = st.checkbox(
        "Enable multi-ticker analysis",
        value=st.session_state["enable_multi"],
    )

    ALL_TICKERS = ["AAPL", "MSFT", "AMZN", "GOOGL", "TSLA", "META", "NFLX"]

    if enable_multi:
        selected_tickers = st.multiselect(
            "Select multiple tickers",
            options=ALL_TICKERS,
            default=st.session_state["tickers"] or ["AAPL", "MSFT", "AMZN"],
            help="Pick 2+ tickers to compare.",
        )
    else:
        selected_ticker = st.selectbox("Select a Stock Ticker", options=ALL_TICKERS, index=0)
        selected_tickers = [selected_ticker]

    st.markdown("### 📅 Time Range")
    years = st.radio(
        "Select time range",
        options=[1, 3, 5],
        index={1: 0, 3: 1, 5: 2}[st.session_state["years"]],
        format_func=lambda y: f"{y} year" if y == 1 else f"{y} years",
        horizontal=False,
    )

    # ── Forecasting controls (single-ticker only) ──────────────────
    st.markdown("### 🔮 Forecast")
    if enable_multi:
        st.caption("⚠️ Forecast is only available in single-ticker mode.")
    enable_forecast = st.checkbox(
        "Show price forecast",
        value=False,
        disabled=enable_multi,
        help="Disable multi-ticker mode to use forecasting.",
    )
    forecast_days = st.slider(
        "Days to forecast",
        min_value=7,
        max_value=90,
        value=30,
        step=7,
        disabled=enable_multi or not enable_forecast,
        help="Only available in single-ticker mode.",
    )

    submitted = st.button("✓ Apply Filters", type="primary", use_container_width=True)


# -------------------------------------------------------------------
# LOAD + CACHE DATA WHEN BUTTON IS PRESSED
# -------------------------------------------------------------------
if submitted:
    if enable_multi and len(selected_tickers) < 2:
        st.error("Please select at least **two** tickers for multi-ticker analysis.")
    else:
        with st.spinner("Fetching market data..."):
            df = load_price_data(selected_tickers, years)
            df = compute_moving_averages(df)

        st.session_state["data"]         = df
        st.session_state["tickers"]      = selected_tickers
        st.session_state["enable_multi"] = enable_multi
        st.session_state["years"]        = years
        st.success("Data loaded successfully.")


# -------------------------------------------------------------------
# MAIN CONTENT
# -------------------------------------------------------------------
data              = st.session_state["data"]
tickers           = st.session_state["tickers"]
enable_multi_state = st.session_state["enable_multi"]

if data is None:
    show_info_box()

# ── SINGLE-TICKER MODE ─────────────────────────────────────────────
elif not enable_multi_state or len(tickers) == 1:
    ticker = tickers[0]

    st.subheader("📈 Price Over Time")
    st.plotly_chart(price_chart_single(data, ticker), use_container_width=True)

    st.subheader("📉 Trend Direction (MA20 & MA50)")
    st.plotly_chart(trend_chart_single(data, ticker), use_container_width=True)

    st.subheader("📊 Daily Returns")
    st.plotly_chart(daily_returns_chart(data, ticker), use_container_width=True)

    st.subheader("🌊 Rolling Volatility (20-day)")
    st.plotly_chart(volatility_chart(data, ticker, window=20), use_container_width=True)

    # ── Forecast section ──────────────────────────────────────────
    if enable_forecast:
        st.subheader(f"🔮 Price Forecast – Next {forecast_days} Business Days")
        history, forecast = make_forecast_df(
            data[data["Ticker"] == ticker], days_ahead=forecast_days
        )
        if forecast.empty:
            st.warning("Not enough data to generate a forecast.")
        else:
            st.plotly_chart(
                plot_forecast(history, forecast, ticker),
                use_container_width=True,
            )
            st.caption(
                "⚠️ This forecast uses a simple **linear trend** model. "
                "It is not financial advice."
            )

# ── MULTI-TICKER MODE ──────────────────────────────────────────────
else:
    st.subheader("📈 Price Over Time (Multi-Ticker)")
    st.plotly_chart(price_chart_multi(data, tickers), use_container_width=True)

    st.subheader("🤝 How Tickers Move Together (Correlation)")
    st.plotly_chart(correlation_heatmap(data, tickers), use_container_width=True)
    st.caption("Correlation is computed on **daily percentage returns** for the selected period.") 