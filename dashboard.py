import streamlit as st
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# PAGE TITLE
# -------------------------------

st.title("📈 Stock Market Data Analyzer")

st.write("Analyze stock market trends using Python and Yahoo Finance.")

# -------------------------------
# USER INPUT
# -------------------------------

ticker = st.text_input("Enter Stock Ticker Symbol", "AAPL")

start_date = st.date_input("Start Date", pd.to_datetime("2023-01-01"))

end_date = st.date_input("End Date", pd.to_datetime("2024-01-01"))

# -------------------------------
# FETCH DATA
# -------------------------------

df = yf.download(ticker, start=start_date, end=end_date)

# Remove multi-index columns
df.columns = df.columns.droplevel(1)

df.columns.name = None

# -------------------------------
# DATA PREVIEW
# -------------------------------

st.subheader("Stock Dataset Preview")

st.dataframe(df.head())

# -------------------------------
# MOVING AVERAGES
# -------------------------------

df['MA20'] = df['Close'].rolling(window=20).mean()

df['MA50'] = df['Close'].rolling(window=50).mean()

# -------------------------------
# STOCK PRICE CHART
# -------------------------------

st.subheader("Closing Price Trend")

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(df.index, df['Close'], label='Closing Price')

ax.set_xlabel("Date")

ax.set_ylabel("Price")

ax.legend()

st.pyplot(fig)

# -------------------------------
# MOVING AVERAGE CHART
# -------------------------------

st.subheader("Moving Average Analysis")

fig2, ax2 = plt.subplots(figsize=(12, 6))

ax2.plot(df.index, df['Close'], label='Closing Price')

ax2.plot(df.index, df['MA20'], label='20-Day MA')

ax2.plot(df.index, df['MA50'], label='50-Day MA')

ax2.set_xlabel("Date")

ax2.set_ylabel("Price")

ax2.legend()

st.pyplot(fig2)

# -------------------------------
# DAILY RETURNS
# -------------------------------

df['Daily Return'] = df['Close'].pct_change()

volatility = df['Daily Return'].std()

# -------------------------------
# METRICS
# -------------------------------

st.subheader("Financial Metrics")

st.write(f"Highest Price: {df['High'].max():.2f}")

st.write(f"Lowest Price: {df['Low'].min():.2f}")

st.write(f"Volatility: {volatility:.4f}")

st.write(f"Average Daily Return: {df['Daily Return'].mean():.4f}")

# -------------------------------
# DISCLAIMER
# -------------------------------

st.warning("This project is for educational purposes only and not financial advice.")