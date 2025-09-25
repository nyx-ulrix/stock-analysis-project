# SMA calculation and visualization (with closing price plotted on a graph)
import matplotlib.pyplot as plt


def analyze_sma(data, sma_period):
    # Extract the dates and closing prices from the current stock data
    dates = data['current_stock_data']['dates']
    close_prices = data['current_stock_data']['close_prices']

    # Calculate daily returns as the percentage change in closing price from the previous day
    daily_returns = []
    for i in range(1, len(close_prices)):
        daily_return = (
            (close_prices[i] - close_prices[i-1]) / close_prices[i-1]) * 100
        daily_returns.append(daily_return)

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

    # Print summary statistics for the daily returns (mean, std, min, max, etc.)
    print("Daily Returns Summary:")
    print(f"Mean Daily Return: {sum(daily_returns) / len(daily_returns):.2f}%")
    print(
        f"Standard Deviation: {(sum([(x - sum(daily_returns)/len(daily_returns))**2 for x in daily_returns]) / len(daily_returns))**0.5:.2f}%")
    print(f"Maximum Daily Return: {max(daily_returns):.2f}%")
    print(f"Minimum Daily Return: {min(daily_returns):.2f}%")
    print(f"Number of trading days: {len(daily_returns)}")
