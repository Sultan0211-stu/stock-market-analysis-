# 📈 Stock Price Analysis & Forecasting App

An interactive, web-based financial dashboard built with Streamlit that allows users to analyze historical stock data, visualize market trends using candlestick charts, and predict future prices using time-series forecasting.

## ✨ Features

* Real-time Data Fetching: Integrates with yfinance to pull the latest market data and live prices for major NSE stocks (e.g., RELIANCE, TCS, HDFC).
* Interactive Visualizations: 
    - Candlestick Charts: Detailed price action views using mplfinance.
    - Trend Lines: Clean line charts for both Opening and Closing prices.
* Advanced Forecasting: Implements Holt-Winters Exponential Smoothing (via statsmodels) to project future price movements for up to 100 days.
* Multi-Stock Comparison: Sidebar selection allows users to compare multiple tickers simultaneously.
* Customizable Timeframes: Toggle between 1-day, 1-month, and 1-year analysis windows.

## 🛠️ Technical Stack

* Frontend: Streamlit
* Data Source: Yahoo Finance API (yfinance)
* Data Manipulation: Pandas
* Financial Plotting: mplfinance
* Statistical Modeling: Statsmodels (Holt-Winters ES)

## 🚀 Installation & Setup

1. Clone the repository:
   git clone https://github.com/Sultan0211-stu/stock-market-analysis-.git
   cd stock-market-analysis-

2. Install all dependencies:
   pip install -r requirements.txt

3. Run the application:
   streamlit run your_filename.py

## 📖 How to Use

1. Select Tickers: Use the sidebar to pick one or more stocks from the dropdown (predominantly NSE India stocks).
2. Choose Range: Select the historical data depth (1 Day to 1 Year).
3. Forecast: Set the number of days you wish to predict into the future.
4. Analyze: View the generated Candlestick patterns, line graphs, and the statistical forecast table.

## 📊 Methodology: Forecasting
The app uses the Holt-Winters Exponential Smoothing model:
* Trend: Added linearly.
* Seasonality: Calculated based on the provided period.
* Disclaimer: Financial forecasting is for educational purposes only and does not constitute financial advice.
