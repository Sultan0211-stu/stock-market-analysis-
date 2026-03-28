import streamlit as st
import pandas as pd
import yfinance as yf
import mplfinance as mpf
from statsmodels.tsa.holtwinters import ExponentialSmoothing
import datetime

# Streamlit configuration
st.set_page_config(page_title="Stock Price Analysis", layout="wide")

def fetch_stock_data(ticker, period):
    """Fetch stock data using yfinance based on a period (e.g., 1d, 1mo, 1y)."""
    stock_data = yf.Ticker(ticker).history(period=period)
    stock_data.reset_index(inplace=True)
    return stock_data

def fetch_live_price(ticker):
    """Fetch live stock price using yfinance."""
    ticker_obj = yf.Ticker(ticker)
    live_price = ticker_obj.info.get('regularMarketPrice', None)
    return live_price

def forecast_stock(data, periods=30):
    """Forecast stock data using Holt-Winters Exponential Smoothing."""
    try:
        model = ExponentialSmoothing(data['Close'], trend="add", seasonal=None, seasonal_periods=12)
        model_fit = model.fit()
        forecast = model_fit.forecast(steps=periods)
        forecast_dates = pd.date_range(start=data.index[-1], periods=periods + 1, freq="D")[1:]
        forecast_df = pd.DataFrame({"Datetime": forecast_dates, "Forecast": forecast})
        return forecast_df
    except Exception as e:
        st.error(f"Error in forecasting: {e}")
        return pd.DataFrame()

# Sidebar configuration for user inputs
st.sidebar.header("Stock Selection")
tickers = st.sidebar.multiselect(
    "Select Tickers", [ "RELIANCE.NS", "TCS.NS", "HDFC.NS", "INFY.NS", "ICICIBANK.NS", "HDFC BANK.NS", "KOTAKBANK.NS", "LARSEN.NS",
    "SBIN.NS", "ITC.NS", "BAJAJFINSV.NS", "BHARTIARTL.NS", "ASIANPAINT.NS", "MARUTI.NS", "TITAN.NS", "ULTRACEMCO.NS",
    "WIPRO.NS", "TATASTEEL.NS", "DIVISLAB.NS", "SUNPHARMA.NS", "POWERGRID.NS", "M&M.NS", "NTPC.NS", "BAJFINANCE.NS",
    "ONGC.NS", "GRASIM.NS", "HCLTECH.NS", "INDUSINDBK.NS", "SHREECEM.NS", "ADANIGREEN.NS", "ADANIPORTS.NS",
    "ZOMATO.NS", "PAYTM.NS", "BIOCON.NS", "JINDALSTEL.NS", "LUPIN.NS", "GAIL.NS", "CIPLA.NS", "TATAMOTORS.NS",
    "DRREDDY.NS", "MOTHERSUMI.NS", "SBI LIFE.NS"
], default=["TCS.NS"]
)
range_options = {"1 Day": "1d", "1 Month": "1mo", "1 Year": "1y"}
selected_range = st.sidebar.selectbox("Select Data Range", list(range_options.keys()))
forecast_periods = st.sidebar.number_input("Forecast Periods (Days)", min_value=1, max_value=100, value=30)

# Main application title
st.title("Stock Price Analysis with Candlestick and Line Graphs")

if tickers:
    for ticker in tickers:
        st.subheader(f"{ticker} Analysis ({selected_range})")

        # Fetch stock data
        period = range_options[selected_range]
        stock_data = fetch_stock_data(ticker, period)

        if not stock_data.empty:
            # Rename the 'Date' column to 'index' and set it as the index
            stock_data.rename(columns={"Date": "index"}, inplace=True)
            stock_data.set_index("index", inplace=True)

            # Fetch live price
            live_price = fetch_live_price(ticker)
            if live_price is not None:
                st.write(f"Live Price for {ticker}: ${live_price:.2f}")
            else:
                st.write(f"Live Price for {ticker}: Not Available")

            # Display opening price
            opening_price = stock_data['Open'].iloc[-1]
            st.write(f"Latest Opening Price for {ticker}: ${opening_price:.2f}")

            # Prepare data for mplfinance
            addplot = mpf.make_addplot(stock_data['Close'], color='red', title="Closing Price")

            # Plot candlestick chart with additional plot
            st.write(f"Candlestick Chart for {ticker}:")
            custom_style = mpf.make_mpf_style(base_mpf_style='charles',
                                             marketcolors=mpf.make_marketcolors(
                                                 up='green', down='red', edge='black', wick='black', volume='blue'
                                             ))
            fig_candle, ax_candle = mpf.plot(
                stock_data,
                type="candle",
                title=f"{ticker} Candlestick Pattern ({selected_range})",
                style="charles",
                volume=True,
                addplot=addplot,
                returnfig=True
            )
            st.pyplot(fig_candle)

            # Plot line graph for closing prices
            st.write(f"Line Graph for {ticker} - Closing Prices:")
            st.line_chart(stock_data["Close"], use_container_width=True)

            # Plot line graph for opening prices
            st.write(f"Line Graph for {ticker} - Opening Prices:")
            st.line_chart(stock_data["Open"], use_container_width=True)

            # Forecasting stock prices
            st.write(f"Forecasting for {ticker}:")
            forecast = forecast_stock(stock_data, forecast_periods)
            if not forecast.empty:
                st.line_chart(forecast.set_index("Datetime")["Forecast"], use_container_width=True)
                st.dataframe(forecast)

            # Display data table
            st.write(f"Stock Data for {ticker}:")
            st.dataframe(stock_data)
        else:
            st.warning(f"No data available for {ticker} in the selected range ({selected_range}).")
else:
    st.warning("Please select at least one ticker to view the analysis.")
