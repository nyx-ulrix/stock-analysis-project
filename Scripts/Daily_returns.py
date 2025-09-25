# Daily Returns Analysis - Calculate and analyze daily stock returns
#install numpy
import numpy as np

DATASETS_FOLDER = '../Datasets'


def analyze_daily_returns(data):
    #find the all close prices from the data dictionary
    close_prices = data['numpy_arrays']['close_prices']
    # Calculate daily returns as percentage change
    daily_returns = np.diff(1,0,close_prices) / close_prices[:-1] * 100 # np.diff calculates the difference between consecutive elements in an array divided by the previous day's close price to get percentage change
    # Print summary statistics
    print(f"Daily Returns Analysis:")
    print(f"Mean Daily Return: {np.mean(daily_returns):.2f}%")
    print(f"Median Daily Return: {np.median(daily_returns):.2f}%")
    print(f"Standard Deviation of Daily Returns: {np.std(daily_returns):.2f}%")
    print(f"Maximum Daily Return: {np.max(daily_returns):.2f}%")
    print(f"Minimum Daily Return: {np.min(daily_returns):.2f}%")
    print(list(daily_returns[1:5]))
    return daily_returns