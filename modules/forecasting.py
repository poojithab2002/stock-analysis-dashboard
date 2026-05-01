from datetime import datetime, timedelta

import numpy as np
import pandas as pd
import plotly.graph_objects as go


def make_forecast_df(df: pd.DataFrame, days_ahead: int = 30) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Fit a simple linear trend on Close prices and project 'days_ahead' into the future.
    Returns (history_df, forecast_df) with Date, Close, Predicted.
    """
    sub = df.copy()
    sub = sub.sort_values("Date")
    sub = sub.dropna(subset=["Close"])

    if sub.empty:
        return sub, pd.DataFrame()

    # Convert dates to numbers
    x = sub["Date"].map(datetime.toordinal).to_numpy()
    y = sub["Close"].to_numpy()

    # Simple linear regression (degree 1)
    coeffs = np.polyfit(x, y, deg=1)
    model = np.poly1d(coeffs)

    last_date = sub["Date"].max()
    future_dates = pd.date_range(last_date + timedelta(days=1), periods=days_ahead, freq="B")  # business days

    x_future = future_dates.map(datetime.toordinal).to_numpy()
    y_future = model(x_future)

    forecast = pd.DataFrame({"Date": future_dates, "Predicted": y_future})

    return sub, forecast


def plot_forecast(history: pd.DataFrame, forecast: pd.DataFrame, ticker: str) -> go.Figure:
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=history["Date"],
            y=history["Close"],
            mode="lines",
            name=f"{ticker} Historical Close",
        )
    )

    fig.add_trace(
        go.Scatter(
            x=forecast["Date"],
            y=forecast["Predicted"],
            mode="lines",
            name=f"{ticker} Forecast (Trend)",
            line=dict(dash="dash"),
        )
    )

    fig.update_layout(
        title=f"Predicted Future Prices (Next {len(forecast)} Business Days)",
        xaxis_title="Date",
        yaxis_title="Price",
        hovermode="x unified",
    )

    return fig
