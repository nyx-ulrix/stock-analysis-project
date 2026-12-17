"""
Simple Moving Average (SMA) Analysis Module

This module calculates and visualizes the Simple Moving Average (SMA)
of a stock's closing price over a user-defined period.

It performs:
- SMA calculation for a given window size
- Comparison of SMA against actual closing prices
- Plotting of both datasets on a single chart for analysis
- Summary output of the first few SMA values

This module is called by main.py when the user selects option 2.
"""
# SMA calculation and visualization (with closing price plotted on a graph)
import datetime
import matplotlib.pyplot as plt


def analyze_sma(stock_info_dict, sma_period):
    """
    Args:
        stock_info_dict (dict): A dictionary containing stock data with the following keys:
            - 'dates' (list or iterable): List of date values corresponding to price data.
            - 'close_prices' (list or iterable): List of closing price values.
        sma_period (int): The number of days over which to calculate the Simple Moving Average.

    Returns:
        None
            The function displays a matplotlib plot comparing the closing prices and
            the computed SMA, but does not return any value.

    Example:
        >>> stock_data = {
        ...     'dates': ['2024-01-01', '2024-01-02', '2024-01-03', '2024-01-04'],
        ...     'close_prices': [100, 105, 102, 108]
        ... }
        >>> analyze_sma(stock_data, sma_period=3)
        # Displays a plot showing the close price and 5-day SMA
    """

    # Extract the dates and closing prices from the current stock data
    dates = stock_info_dict['dates']
    close_prices = stock_info_dict['close_prices']

    if sma_period > len(close_prices):
        print(f"SMA period {sma_period} is longer than the dataset ({len(close_prices)} days).")
        return

    # Calculate the Simple Moving Average (SMA) over the specified period
    sma_values = []
    for i in range(sma_period - 1, len(close_prices)):
        sma_value = sum(close_prices[i - sma_period + 1:i + 1]) / sma_period
        sma_values.append(sma_value)

    # Convert tuples to lists for matplotlib compatibility
    dates_list = [datetime.date.fromisoformat(d) for d in dates]
    close_prices_list = list(close_prices)
    
    # Sets Plot Size
    plt.figure(figsize=(12, 6))

    # Plot the closing prices graph
    plt.plot(dates_list, close_prices_list, label='Close Price', color='blue', linewidth = 2)

    # Plot SMA graph
    sma_dates = dates_list[sma_period - 1:]
    plt.plot(sma_dates, sma_values, label=f'{sma_period}-Day SMA', color='orange', linewidth = 2)

    # labels the title of the graph, x, and y axes and adds a legend
    plt.title('Close Price and Simple Moving Average')
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend()

    # Display the graph
    plt.show()

    # Summary output
    print(f"\nSMA({sma_period}) calculated successfully.")
    print(f"First 5 SMA values: {[f'{v:.2f}' for v in sma_values[:5]]}")