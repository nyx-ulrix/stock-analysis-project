"""Self-check for the analysis modules. Run from anywhere: python Scripts/test_analysis.py"""
import contextlib
import io

import matplotlib
matplotlib.use("Agg")

import Buy_Sell_Algorithmn
import Daily_returns
import Upward_downward_runs
from Data_breakdown import get_data_tuples

quiet = contextlib.redirect_stdout(io.StringIO())

# Daily returns: (110 - 100) / 100 = 10%
assert Daily_returns.daily_retrun_calculator((100, 110, 99)) == [10.0, -10.0]

# Runs: one entry per day-to-day move, flat days included, and the last streak counts
prices = (1, 2, 3, 3, 3, 2, 1, 2, 3, 4)
with quiet:
    trend = Upward_downward_runs.up_and_down_trend_cal(prices)
assert trend == [1, 1, 0, 0, 2, 2, 1, 1, 1], trend

# Max profit: buys at each local low, sells at the next local high, reinvests
data = {'close_prices': (5, 4, 6, 3, 8), 'low_prices': (5, 4, 6, 3, 8), 'high_prices': (5, 4, 6, 3, 8)}
res = Buy_Sell_Algorithmn.StockTradingAlgorithm(100).calculate_max_profit(data)
assert [(t['buy_day'], t['sell_day']) for t in res['trades']] == [(1, 2), (3, 4)]
assert res['final_portfolio_value'] == 400  # 25 shares 4->6 = 150, then 50 shares 3->8 = 400

# Real dataset: the runs module and the daily-returns module must agree on up days
nvda = get_data_tuples('NVDA_daily_data.csv')
with quiet:
    trend = Upward_downward_runs.up_and_down_trend_cal(nvda['close_prices'])
returns = Daily_returns.daily_retrun_calculator(nvda['close_prices'])
assert len(trend) == len(nvda['dates']) - 1
assert trend.count(1) == sum(r > 0 for r in returns)
print("all checks passed")
