# SMA calculation and visualization (with closing price plotted on a graph)
import matplotlib.pyplot as plt


def analyze_sma(stock_info_dict, sma_period):
    # Extract the dates and closing prices from the current stock data
    dates = stock_info_dict['dates']
    close_prices = stock_info_dict['close_prices']

    # calls the daily returns function from the Daily returns script to calculate daily returns as the percentage change in closing price from the previous day

    # Calculate the Simple Moving Average (SMA) over the specified period
    sma_values = []
    for i in range(sma_period - 1, len(close_prices)):
        sma_value = sum(close_prices[i - sma_period + 1:i + 1]) / sma_period
        sma_values.append(sma_value)

    # Convert tuples to lists for plotting
    dates_list = list(dates)
    close_prices_list = list(close_prices)

    # Plot both the closing prices and the SMA on the same graph for comparison
    plt.figure(figsize=(12, 6))
    plt.plot(dates_list, close_prices_list, label='Close Price', color='blue')

    # Plot SMA (only for valid SMA periods)
    sma_dates = dates_list[sma_period - 1:]
    plt.plot(sma_dates, sma_values,
             label=f'{sma_period}-Day SMA', color='orange')
    plt.title('Close Price and Simple Moving Average')
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend()
    plt.grid(True)
    plt.show()


