import pandas as pd


def compute_moving_averages(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute MA20 and MA50 per ticker, safely handling multi-ticker data.

    Input: tidy dataframe with columns: Date, Ticker, Close (at least).
    Output: same dataframe with extra columns MA20, MA50.
    """
    if "Close" not in df.columns:
        raise KeyError("Dataframe must contain a 'Close' column.")

    # Work on a copy to avoid side effects
    df = df.copy()

    df = df.sort_values(["Ticker", "Date"])

    # Group by ticker so each moving average is per-series, not across tickers
    df["MA20"] = (
        df.groupby("Ticker")["Close"]
        .transform(lambda s: s.rolling(window=20, min_periods=1).mean())
    )
    df["MA50"] = (
        df.groupby("Ticker")["Close"]
        .transform(lambda s: s.rolling(window=50, min_periods=1).mean())
    )

    return df
