# SMA calculation. (with closing price both in a graph)
import pandas as pd
import matplotlib.pyplot as plt

def analyze_sma(data, sma_period=5):
    # Extract dates and closing prices
    dates = data['raw_data']['dates']
    close_prices = pd.Series(data['numpy_arrays']['close_prices'], index=pd.to_datetime(dates))

    # Calculate daily returns
    daily_returns = close_prices.pct_change()

    # Calculate SMA
    sma = close_prices.rolling(window=sma_period).mean()

    # Plot closing price and SMA
    plt.figure(figsize=(12, 6))
    plt.plot(close_prices.index, close_prices, label='Close Price', color='blue')
    plt.plot(close_prices.index, sma, label=f'{sma_period}-Day SMA', color='orange')
    plt.title('Close Price and Simple Moving Average')
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend()
    plt.grid(True)
    plt.show()

    # Print summary statistics
    print("Daily Returns Summary:")
    print(daily_returns.describe())


