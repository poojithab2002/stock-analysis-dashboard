# 📊 Stock Analysis & Forecasting Dashboard

An interactive web dashboard for analyzing stock market data, built with Python and Streamlit.

---

## 🚀 Features

**Single Ticker Mode**
- Historical closing price chart
- Moving average trend lines (MA20 & MA50)
- Daily returns bar chart (green/red)
- 20-day rolling volatility
- Linear price forecasting (user-defined horizon)

**Multi Ticker Mode**
- Side-by-side price comparison
- Correlation heatmap of daily returns

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Streamlit | Web app framework |
| Plotly | Interactive charts |
| yFinance | Live stock data |
| Pandas | Data processing |
| NumPy | Forecasting (linear regression) |

---

## ▶️ How to Run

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

The app will open at `http://localhost:8501`

---

## 📁 Project Structure

```
stock-dashboard/
│
├── app.py                  # Main app entry point
├── requirements.txt        # Dependencies
│
└── modules/
    ├── data_loader.py      # Fetches data from yFinance
    ├── preprocess.py       # Computes moving averages
    ├── charts.py           # All Plotly visualizations
    ├── forecasting.py      # Linear regression forecast
    └── utils.py            # Helper functions
```

---

## 📈 Supported Tickers

`AAPL` `MSFT` `AMZN` `GOOGL` `TSLA` `META` `NFLX`

---

## ⚠️ Disclaimer

Price forecasts are based on a simple linear trend model and are intended for educational purposes only. This is not financial advice.
