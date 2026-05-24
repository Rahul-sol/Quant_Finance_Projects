# Project 1: SMA Crossover Trading Strategy
# Name: Rahul Solanki
# Description:
# This project implements a Simple Moving Average crossover strategy
# using RIL closing price data. A buy signal is generated when the
# 20-day SMA crosses above the 50-day SMA, and a sell signal is generated
# when the 20-day SMA crosses below the 50-day SMA.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# --------------------------------------------------
# Step 1: Read closing price data
# --------------------------------------------------

file_path = "data/RIL_Closing.csv"

df = pd.read_csv(file_path)


# --------------------------------------------------
# Step 2: Prepare the data
# --------------------------------------------------

df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

df = df.sort_values('Date')


# --------------------------------------------------
# Step 3: Calculate Simple Moving Averages
# --------------------------------------------------

short_window = 20
long_window = 50

df['SMA_20'] = df['Close'].rolling(window=short_window).mean()
df['SMA_50'] = df['Close'].rolling(window=long_window).mean()


# --------------------------------------------------
# Step 4: Generate trading signals
# --------------------------------------------------

df['Signal'] = np.where(df['SMA_20'] > df['SMA_50'], 1, 0)

df['Position'] = df['Signal'].diff()


# --------------------------------------------------
# Step 5: Create buy and sell signal table
# --------------------------------------------------

signals = df[df['Position'].isin([1, -1])].copy()

signals['Action'] = signals['Position'].map({
    1: 'Buy',
    -1: 'Sell'
})

print("SMA Crossover Buy and Sell Signals:")
print(signals[['Date', 'Close', 'SMA_20', 'SMA_50', 'Action']])


# --------------------------------------------------
# Step 6: Plot SMA crossover strategy
# --------------------------------------------------

plt.figure(figsize=(14, 7))

plt.plot(
    df['Date'],
    df['Close'],
    label='Close Price'
)

plt.plot(
    df['Date'],
    df['SMA_20'],
    label='20-Day SMA'
)

plt.plot(
    df['Date'],
    df['SMA_50'],
    label='50-Day SMA'
)

plt.scatter(
    df[df['Position'] == 1]['Date'],
    df[df['Position'] == 1]['Close'],
    marker='^',
    s=120,
    label='Buy Signal'
)

plt.scatter(
    df[df['Position'] == -1]['Date'],
    df[df['Position'] == -1]['Close'],
    marker='v',
    s=120,
    label='Sell Signal'
)

plt.title("RIL SMA Crossover Strategy")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("charts/sma_crossover_strategy_chart.png", dpi=300)
plt.show()