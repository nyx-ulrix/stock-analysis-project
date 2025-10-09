"""
Daily Returns Analysis Module

This module calculates and displays the daily percentage returns
of a stock using its closing prices.

It performs:
- Calculation of day-to-day percentage change in closing price
- Computation of basic statistics (mean, median, standard deviation)
- Identification of maximum and minimum daily returns
- Displays sample data to give an overview of daily movement

This module is called by main.py when the user selects option 1.
"""

def analyze_daily_returns(stock_info_dict):
    """
    Analyze the daily percentage returns of the given stock data.

    Args:
        stock_info_dict (dict): A dictionary containing stock price data with keys:
            - 'close_prices' (list[float]): Closing prices for each day.

    Returns:
        list[float]: A list of calculated daily returns in percentage form.
    """

    # Extract closing prices from the input dictionary
    close_prices = stock_info_dict['close_prices']

    # Calculate daily returns (% change)
# Daily Returns Analysis - Calculate and analyze daily stock returns

def daily_retrun_calculator(close_prices):
    # Calculate daily returns as percentage change
    # Calculate the difference between consecutive elements in the tuple divided by the previous day's close price to get percentage change
    daily_returns = []
    for i in range(1, len(close_prices)):
        daily_return = ((close_prices[i] - close_prices[i - 1]) / close_prices[i - 1]) * 100
        daily_returns.append(daily_return)

    # Display results summary
    print("Daily Returns Analysis:")
    return daily_returns


def analyze_daily_returns(stock_info_dict):
    # Find all close prices from the current stock data dictionary
    # close_prices = stock_info_dict['close_prices']

    daily_returns = daily_retrun_calculator(stock_info_dict['close_prices'])

    # Print summary statistics
    print(f"Daily Returns Analysis:")

    # Calculate mean
    mean_return = sum(daily_returns) / len(daily_returns)
    print(f"Mean Daily Return: {mean_return:.2f}%")

    # Calculate median
    sorted_returns = sorted(daily_returns)
    n = len(sorted_returns)
    if n % 2 == 0:
        median = (sorted_returns[n // 2 - 1] + sorted_returns[n // 2]) / 2
    else:
        median = sorted_returns[n // 2]
    print(f"Median Daily Return: {median:.2f}%")

    # Calculate standard deviation
    variance = sum([(x - mean_return) ** 2 for x in daily_returns]) / len(daily_returns)
    std_dev = variance ** 0.5
    print(f"Standard Deviation of Daily Returns: {std_dev:.2f}%")

    # Identify max and min daily returns
    print(f"Maximum Daily Return: {max(daily_returns):.2f}%")
    print(f"Minimum Daily Return: {min(daily_returns):.2f}%")

    # --- Added features for richer analysis ---

    # Win rate (how often the stock went up day to day)
    up_days = sum(1 for r in daily_returns if r > 0)
    win_rate = (up_days / len(daily_returns)) * 100
    print(f"Win Rate (days up): {win_rate:.1f}%")

    # Longest up/down streaks (consecutive up or down days)
    def longest_streak(returns, positive=True):
        best = cur = 0
        for r in returns:
            ok = r > 0 if positive else r < 0
            if ok:
                cur += 1
                best = max(best, cur)
            else:
                cur = 0
        return best

    longest_up = longest_streak(daily_returns, positive=True)
    longest_down = longest_streak(daily_returns, positive=False)
    print(f"Longest Up Streak: {longest_up} days")
    print(f"Longest Down Streak: {longest_down} days")

    # Cumulative return over the whole period
    first_close = stock_info_dict['close_prices'][0]
    last_close = stock_info_dict['close_prices'][-1]
    cumulative_return = ((last_close / first_close) - 1) * 100
    print(f"Cumulative Return (period): {cumulative_return:.2f}%")

    # First 5 daily returns formatted to 2 decimal places
    print(f"First 5 daily returns: {[f'{x:.2f}%' for x in daily_returns[:5]]}")

    return daily_returns