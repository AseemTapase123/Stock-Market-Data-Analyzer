import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# USER INPUT
# -------------------------------

ticker = "AAPL"
start_date = "2023-01-01"
end_date = "2024-01-01"

# -------------------------------
# FETCH STOCK DATA
# -------------------------------

print("Fetching stock data...")

df = yf.download(ticker, start=start_date, end=end_date)

# Remove multi-level columns from yfinance
df.columns = df.columns.droplevel(1)

# Remove column label name
df.columns.name = None

# Save raw stock data
df.to_csv("data/stock_data.csv")

print("\nStock Dataset Preview:\n")
print(df.head())

# -------------------------------
# DATA CLEANING
# -------------------------------

print("\nChecking missing values...\n")
print(df.isnull().sum())

# Remove missing values
df.dropna(inplace=True)

# -------------------------------
# DAILY RETURNS
# -------------------------------

df['Daily Return'] = df['Close'].pct_change()

# -------------------------------
# MOVING AVERAGES
# -------------------------------

df['MA20'] = df['Close'].rolling(window=20).mean()

df['MA50'] = df['Close'].rolling(window=50).mean()

# -------------------------------
# VOLATILITY ANALYSIS
# -------------------------------

volatility = df['Daily Return'].std()

# -------------------------------
# HIGH & LOW PRICE ANALYSIS
# -------------------------------

highest_price = df['High'].max()

lowest_price = df['Low'].min()

# -------------------------------
# PRINT RESULTS
# -------------------------------

print("\n===== STOCK ANALYSIS SUMMARY =====\n")

print(f"Ticker: {ticker}")

print(f"Analysis Period: {start_date} to {end_date}")

print(f"\nHighest Price: {highest_price:.2f}")

print(f"Lowest Price: {lowest_price:.2f}")

print(f"Volatility: {volatility:.4f}")

print(f"Average Daily Return: {df['Daily Return'].mean():.4f}")

# -------------------------------
# CLOSING PRICE CHART
# -------------------------------

plt.figure(figsize=(12, 6))

plt.plot(df.index, df['Close'], label='Closing Price')

plt.title(f'{ticker} Closing Price Trend')

plt.xlabel('Date')

plt.ylabel('Price')

plt.legend()

plt.grid(True)

plt.savefig('images/closing_price_chart.png')

plt.close()

# -------------------------------
# MOVING AVERAGE CHART
# -------------------------------

plt.figure(figsize=(12, 6))

plt.plot(df.index, df['Close'], label='Closing Price')

plt.plot(df.index, df['MA20'], label='20-Day Moving Average')

plt.plot(df.index, df['MA50'], label='50-Day Moving Average')

plt.title(f'{ticker} Moving Average Analysis')

plt.xlabel('Date')

plt.ylabel('Price')

plt.legend()

plt.grid(True)

plt.savefig('images/moving_average_chart.png')

plt.close()

# -------------------------------
# DAILY RETURN DISTRIBUTION
# -------------------------------

plt.figure(figsize=(10, 5))

sns.histplot(df['Daily Return'].dropna(), bins=50)

plt.title('Daily Return Distribution')

plt.xlabel('Daily Return')

plt.ylabel('Frequency')

plt.grid(True)

plt.savefig('images/daily_return_distribution.png')

plt.close()

# -------------------------------
# SUMMARY REPORT GENERATION
# -------------------------------

report = f"""
========================================
        STOCK MARKET ANALYSIS REPORT
========================================

Ticker Symbol:
{ticker}

Analysis Period:
{start_date} to {end_date}

----------------------------------------
PRICE ANALYSIS
----------------------------------------

Highest Price: {highest_price:.2f}

Lowest Price: {lowest_price:.2f}

Average Closing Price:
{df['Close'].mean():.2f}

----------------------------------------
RISK ANALYSIS
----------------------------------------

Volatility:
{volatility:.4f}

Average Daily Return:
{df['Daily Return'].mean():.4f}

----------------------------------------
OBSERVATIONS
----------------------------------------

1. Stock price trends analyzed successfully.

2. Moving averages indicate overall market trend.

3. Volatility helps estimate stock risk.

4. Daily returns show stock performance.

========================================
DISCLAIMER
========================================

This project is for educational purposes only.

It is NOT financial or investment advice.

========================================
"""

# Save report
with open("reports/summary_report.txt", "w") as file:
    file.write(report)

# -------------------------------
# FINAL STATUS
# -------------------------------

print("\nReport generated successfully!")

print("\nFiles Generated:")

print("1. data/stock_data.csv")

print("2. images/closing_price_chart.png")

print("3. images/moving_average_chart.png")

print("4. images/daily_return_distribution.png")

print("5. reports/summary_report.txt")

print("\nProject executed successfully!")

print("\nCharts saved successfully!")

print("Report generated successfully!")

print("\nProject executed successfully!")