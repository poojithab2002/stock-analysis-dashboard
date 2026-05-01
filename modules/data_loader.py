import pandas as pd
import yfinance as yf
from typing import List, Union


def _to_list(tickers: Union[str, List[str]]) -> List[str]:
    if isinstance(tickers, str):
        return [tickers]
    return list(tickers)


def load_price_data(
    tickers: Union[str, List[str]],
    years: int = 3,
) -> pd.DataFrame:
    """
    Fetch historical price data for one or more tickers and return
    a tidy dataframe with columns:

    Date | Ticker | Open | High | Low | Close | Volume
    """
    tickers_list = _to_list(tickers)

    # Use yfinance; period is expressed in years
    raw = yf.download(
        tickers_list,
        period=f"{years}y",
        auto_adjust=False,
        progress=False,
    )

    if raw.empty:
        raise ValueError("No data returned from Yahoo Finance. Check ticker symbols.")

    # Case 1: multiple tickers => MultiIndex columns: (field, ticker)
    if isinstance(raw.columns, pd.MultiIndex):
        # Move ticker from column level into a normal column
        tidy = (
            raw.stack(level=1)
            .reset_index()
            .rename(columns={"level_1": "Ticker"})
        )
    else:
        # Case 2: single ticker => regular columns
        tidy = raw.reset_index()
        tidy["Ticker"] = tickers_list[0]

    # Keep only the columns we care about
    expected_cols = ["Date", "Ticker", "Open", "High", "Low", "Close", "Volume"]
    # Some indices might be missing (e.g., Volume for some assets); be defensive
    tidy = tidy[[c for c in expected_cols if c in tidy.columns]]

    # Ensure types are sensible
    tidy["Date"] = pd.to_datetime(tidy["Date"])
    tidy = tidy.sort_values(["Ticker", "Date"]).reset_index(drop=True)

    return tidy
