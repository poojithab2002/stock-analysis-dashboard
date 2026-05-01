# 📊 Stock Analysis & Forecasting Dashboard

An interactive web dashboard for analyzing stock market data, built with Python and Streamlit.

🔗 **Live App:** [stock-data-viz.streamlit.app](https://stock-data-viz.streamlit.app)

---

## 📌 Overview

This dashboard allows users to explore and analyze historical stock data for 7 major tickers. It supports both single-stock deep analysis and multi-stock comparison, with an optional price forecasting feature powered by linear regression.

---

## ✨ Features

### Single Ticker Mode
| Feature | Description |
|---|---|
| 📈 Price Over Time | Historical closing price chart |
| 📉 Trend Direction | MA20 & MA50 moving average overlays |
| 📊 Daily Returns | Green/red bar chart of daily % gains and losses |
| 🌊 Rolling Volatility | 20-day rolling standard deviation of returns |
| 🔮 Price Forecast | Linear trend projection over a user-defined horizon |

### Multi Ticker Mode
| Feature | Description |
|---|---|
| 📈 Price Comparison | Side-by-side closing price chart for selected tickers |
| 🤝 Correlation Heatmap | Correlation matrix of daily returns across tickers |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| [Streamlit](https://streamlit.io) | Web app framework |
| [Plotly](https://plotly.com) | Interactive charts |
| [yFinance](https://pypi.org/project/yfinance/) | Live stock data from Yahoo Finance |
| [Pandas](https://pandas.pydata.org) | Data processing and time-series handling |
| [NumPy](https://numpy.org) | Linear regression for price forecasting |

---

## ▶️ Run Locally

**1. Clone the repository**
```bash
git clone https://github.com/poojithab2002/stock-analysis-dashboard.git
cd stock-analysis-dashboard
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run the app**
```bash
streamlit run app.py
```

App opens at `http://localhost:8501`

---

## 📁 Project Structure

```
stock-dashboard/
│
├── app.py                  # Main app - UI, sidebar, layout
├── requirements.txt        # Python dependencies
│
└── modules/
    ├── data_loader.py      # Fetches historical data via yFinance
    ├── preprocess.py       # Computes MA20 & MA50
    ├── charts.py           # All Plotly visualizations
    ├── forecasting.py      # Linear regression forecast
    └── utils.py            # Helper functions
```

---

## 📈 Supported Tickers

`AAPL` &nbsp; `MSFT` &nbsp; `AMZN` &nbsp; `GOOGL` &nbsp; `TSLA` &nbsp; `META` &nbsp; `NFLX`

---

## ⚠️ Disclaimer

Price forecasts are based on a simple linear trend model for educational purposes only. This is **not financial advice**.
