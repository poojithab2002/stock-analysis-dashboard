import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from typing import List


# -------------------------------------------------------------------
# SINGLE-TICKER CHARTS
# -------------------------------------------------------------------
def price_chart_single(df: pd.DataFrame, ticker: str):
    data = df[df["Ticker"] == ticker].sort_values("Date")

    fig = px.line(
        data,
        x="Date",
        y="Close",
        title=f"Closing Price Over Time – {ticker}",
    )
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Price (USD)",
        hovermode="x unified",
    )
    return fig


def trend_chart_single(df: pd.DataFrame, ticker: str):
    data = df[df["Ticker"] == ticker].sort_values("Date")

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=data["Date"], y=data["Close"], mode="lines", name="Close"))
    fig.add_trace(go.Scatter(x=data["Date"], y=data["MA20"],  mode="lines", name="MA20"))
    fig.add_trace(go.Scatter(x=data["Date"], y=data["MA50"],  mode="lines", name="MA50"))

    fig.update_layout(
        title=f"Trend Direction for {ticker} (Close, MA20, MA50)",
        xaxis_title="Date",
        yaxis_title="Price (USD)",
        hovermode="x unified",
    )
    return fig


def daily_returns_chart(df: pd.DataFrame, ticker: str):
    """Bar chart of daily percentage returns, coloured green/red."""
    data = df[df["Ticker"] == ticker].sort_values("Date").copy()
    data["Return"] = data["Close"].pct_change() * 100          # percent
    data = data.dropna(subset=["Return"])
    data["Color"] = data["Return"].apply(lambda r: "gain" if r >= 0 else "loss")

    fig = px.bar(
        data,
        x="Date",
        y="Return",
        color="Color",
        color_discrete_map={"gain": "#26a69a", "loss": "#ef5350"},
        title=f"Daily Returns (%) – {ticker}",
    )
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Return (%)",
        hovermode="x unified",
        showlegend=False,
    )
    return fig


def volatility_chart(df: pd.DataFrame, ticker: str, window: int = 20):
    """Rolling standard deviation of daily returns as a proxy for volatility."""
    data = df[df["Ticker"] == ticker].sort_values("Date").copy()
    data["Return"] = data["Close"].pct_change()
    data["Volatility"] = data["Return"].rolling(window=window, min_periods=1).std() * 100

    fig = px.area(
        data,
        x="Date",
        y="Volatility",
        title=f"{window}-Day Rolling Volatility – {ticker}",
        color_discrete_sequence=["#7e57c2"],
    )
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Volatility (std %)",
        hovermode="x unified",
    )
    return fig


# -------------------------------------------------------------------
# MULTI-TICKER CHARTS
# -------------------------------------------------------------------
def price_chart_multi(df: pd.DataFrame, tickers: List[str]):
    data = df[df["Ticker"].isin(tickers)].sort_values(["Ticker", "Date"])

    fig = px.line(
        data,
        x="Date",
        y="Close",
        color="Ticker",
        title="Closing Price Over Time – Multiple Tickers",
    )
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Price (USD)",
        hovermode="x unified",
        legend_title_text="Ticker",
    )
    return fig


def correlation_heatmap(df: pd.DataFrame, tickers: List[str]):
    """Compute daily returns per ticker and show correlation matrix."""
    data = df[df["Ticker"].isin(tickers)].copy()
    data = data.sort_values(["Ticker", "Date"])

    wide    = data.pivot(index="Date", columns="Ticker", values="Close")
    returns = wide.pct_change().dropna(how="all")
    corr    = returns.corr()

    fig = px.imshow(
        corr,
        x=corr.columns,
        y=corr.index,
        text_auto=".2f",
        title="Correlation of Daily Returns",
        aspect="auto",
    )
    fig.update_layout(xaxis_title="Ticker", yaxis_title="Ticker")
    return fig