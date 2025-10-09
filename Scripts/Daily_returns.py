# Daily Returns Analysis - Calculate and analyze daily stock returns

def daily_retrun_calculator(close_prices):
    # Calculate daily returns as percentage change
    # Calculate the difference between consecutive elements in the tuple divided by the previous day's close price to get percentage change
    daily_returns = []
    for i in range(1, len(close_prices)):
        daily_return = (
            (close_prices[i] - close_prices[i-1]) / close_prices[i-1]) * 100
        daily_returns.append(daily_return)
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
        median = (sorted_returns[n//2 - 1] + sorted_returns[n//2]) / 2
    else:
        median = sorted_returns[n//2]
    print(f"Median Daily Return: {median:.2f}%")

    # Calculate standard deviation
    variance = sum([(x - mean_return)**2 for x in daily_returns]
                   ) / len(daily_returns)
    std_dev = variance**0.5
    print(f"Standard Deviation of Daily Returns: {std_dev:.2f}%")

    print(f"Maximum Daily Return: {max(daily_returns):.2f}%")
    print(f"Minimum Daily Return: {min(daily_returns):.2f}%")
    print(f"First 5 daily returns: {daily_returns[:5]}")
    return daily_returns
