"""
Daily Returns Analysis Module

This module calculates and displays the daily percentage returns of a stock based on its closing prices.

It performs the following tasks:
1. Calculation of day to day percentage change in closing price
2. Computation of basic statistics (e.g. mean, median, and standard deviation)
3. Identification of max and min daily returns
4. Displays sample data to give an overview of daily movements

This module is called by main.py when the user selects option 1.
"""


def analyze_daily_returns(stock_info_dict):
    """
    Analyze the daily percentage returns of the given stock data.

    Args: 
        stock_info_dict: Dictionary that contains stock price data with key 'close_prices' (list[float]): Closing prices for each day.

    Returns:
        list[float]: A list of calculated daily returns in percentage form.
    """

    # Extract closing prices from the input dictionary
    close_prices = stock_info_dict['close_prices']

    # Calculate daily returns as percentage change
    daily_returns = []
    for i in range(1, len(close_prices)):
        # Calculate the daily percentage change between consecutive closing prices
        daily_return = ((close_prices[i] - close_prices[i-1]) / close_prices[i-1]) * 100
        daily_returns.append(daily_return)
    
    # Display results summary
    print(f"Daily Returns Analysis:")

    # Calculate mean
    mean_return = sum(daily_returns) / len(daily_returns)
    print(f"Mean Daily Return: {mean_return:.2f}%")

    # Calculate median
    sorted_returns = sorted(daily_returns)
    n = len(sorted_returns)
    if n % 2 == 0:
        median = (sorted_returns[n//2 - 1] + sorted_returns[n//2]) / 2
    else:
        median = sorted_returns[n//2]
    print(f"Median Daily Return: {median:.2f}%")

    # Calculate standard deviation
    variance = sum([(x - mean_return)**2 for x in daily_returns]
                   ) / len(daily_returns)
    std_dev = variance**0.5
    print(f"Standard Deviation of Daily Returns: {std_dev:.2f}%")

    # Identify max and min daily returns
    print(f"Maximum Daily Return: {max(daily_returns):.2f}%")
    print(f"Minimum Daily Return: {min(daily_returns):.2f}%")
    print(f"First 5 daily returns: {[f'{x:.2f}%' for x in daily_returns[:5]]}")
    return daily_returns