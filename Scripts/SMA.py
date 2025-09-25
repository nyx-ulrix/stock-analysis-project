# SMA calculation and visualization (with closing price plotted on a graph)
import pandas as pd
import matplotlib.pyplot as plt

def analyze_sma(data, sma_period):
    # Extract the list of dates and closing prices from the data dictionary
    dates = data['raw_data']['dates']
    close_prices = pd.Series(data['numpy_arrays']['close_prices'], index=pd.to_datetime(dates))

    # Calculate daily returns as the percentage change in closing price from the previous day
    daily_returns = close_prices.pct_change()

    # Calculate the Simple Moving Average (SMA) over the specified period
    sma = close_prices.rolling(window=sma_period).mean()

    # Plot both the closing prices and the SMA on the same graph for comparison
    plt.figure(figsize=(12, 6))
    plt.plot(close_prices.index, close_prices, label='Close Price', color='blue')
    plt.plot(close_prices.index, sma, label=f'{sma_period}-Day SMA', color='orange')
    plt.title('Close Price and Simple Moving Average')  
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend()
    plt.grid(True)
    plt.show()

    # Print summary statistics for the daily returns (mean, std, min, max, etc.)
    print("Daily Returns Summary:")
    print(daily_returns.describe())


