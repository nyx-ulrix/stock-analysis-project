# Reference

All modules live in `Scripts/` and import each other by module name, so run them with `Scripts/` on `sys.path` (running `python Scripts/main.py` does this).

## Data format

`Datasets/*.csv`, one row per trading day, oldest first:

| Column | Type | Used by |
|---|---|---|
| `Date` | `YYYY-MM-DD` | all (labels, chart x-axis) |
| `Open` | float | loaded, unused |
| `High` | float | max profit (sell price, peak detection) |
| `Low` | float | max profit (buy price, trough detection) |
| `Close` | float | daily returns, SMA, runs |
| `Adj Close` | float | loaded, unused |
| `Volume` | int | loaded, unused |

## `Data_breakdown.py`

### `DATASETS_FOLDER`
Absolute path of `Datasets/`, worked out from this file's location.

### `REQUIRED_COLUMNS`
`['Date', 'Open', 'High', 'Low', 'Close', 'Adj Close', 'Volume']`

### `get_data_tuples(filename) -> dict`
Reads `DATASETS_FOLDER/filename` and returns a dict of tuples, all the same length:
`dates` (str), `open_prices`, `high_prices`, `low_prices`, `close_prices`, `adj_close_prices` (float), `volumes` (int).

Raises `FileNotFoundError` if the file is missing, `KeyError` if a required column is missing, `ValueError` if a value does not parse.

## `main.py`

| Function | Purpose |
|---|---|
| `get_available_csv_files()` | Sorted list of `.csv` names in `Datasets/`; `[]` if the folder is missing. |
| `display_csv_selection()` | Prints the list and loops until a valid number is entered; returns the filename or `None`. |
| `display_analysis_menu()` | Prints options 1 to 4 and loops until a valid choice; returns the int. |
| `run_analysis(choice, stock_info_dict)` | Dispatches to the module for the choice; asks for the SMA period (positive int) for option 2. |
| `main()` | Pick a file, load it, then menu loop until the user answers anything but `y` / `yes`. |

## `Daily_returns.py`

### `daily_retrun_calculator(close_prices) -> list[float]`
Percentage change between consecutive closes: `(close[i] - close[i-1]) / close[i-1] * 100`. Returns `len(close_prices) - 1` values.

### `analyze_daily_returns(stock_info_dict) -> list[float]`
Prints, from the daily returns:

- mean, median (middle value, or mean of the two middle values), population standard deviation
- maximum and minimum
- win rate: share of returns above 0
- longest run of consecutive positive returns and of negative returns (a 0% day breaks both)
- cumulative return: `last_close / first_close - 1`
- the first five returns

Returns the list of daily returns.

## `SMA.py`

### `analyze_sma(stock_info_dict, sma_period) -> None`
Computes the simple moving average for every day that has `sma_period` days of history:

`SMA[i] = (close[i - n + 1] + ... + close[i]) / n`

so the first value is on day `n`. Plots close (blue) and SMA (orange) against real dates, shows the window, then prints the first five SMA values. Prints a message and returns if `sma_period` is longer than the data.

## `Buy_Sell_Algorithmn.py`

### `class StockTradingAlgorithm(init_capital=1000)`
State: `init_capital`, `avail_fund`, `portfolio_value`, `trades`, `current_shares`, `current_investment`. Money is held as Python floats.

### `StockTradingAlgorithm.calculate_max_profit(stock_data, dates=None) -> dict`
Greedy peak-and-trough walk over the series (`stock_data` needs `close_prices`, `low_prices`, `high_prices`):

1. From index `i`, move forward while tomorrow's low is not higher than today's. That index is a local trough: buy as many whole shares as the cash allows at that day's **low**.
2. From the next day, move forward while tomorrow's high is not lower than today's. That index is a local peak: sell all shares at that day's **high**.
3. Continue from the day after the sale. Stop at the end of the data.

Cash left over from rounding to whole shares is carried forward. Each trade is recorded as a dict: `buy_day`, `sell_day`, `buy_date`, `sell_date`, `buy_price`, `sell_price`, `shares`, `profit`, `portfolio_value`, `avail_fund`.

Returns `{"final_portfolio_value": float, "trades": list}`. With fewer than two days it returns the starting capital and no trades. `dates` defaults to `"Day 0"`, `"Day 1"`, ...

This runs in O(n). Because it buys at the low and sells at the high with full knowledge of the future and no costs, it is an upper bound, not a strategy.

### `print_trading_summary(results) -> None`
Prints initial capital, final value, total profit, % return and a table of every trade. Expects `results["initial_capital"]` to be set.

### `run_trading_algorithm(stock_info_dict) -> None`
Runs the algorithm with $1,000 and prints the summary.

## `Upward_downward_runs.py`

### `up_and_down_trend_cal(close_prices) -> list[int]`
Compares each close with the next one and returns one entry per pair (`len(close_prices) - 1` entries):

| Value | Meaning |
|---|---|
| `1` | next close is higher (up day) |
| `2` | next close is lower (down day) |
| `0` | unchanged |

It also tracks streak lengths: a streak ends when the direction flips or the price is unchanged, and the streak still running at the end of the data counts. Prints the number of up days, down days, and the longest up and down streak.

Example: closes `1 2 3 3 3 2 1 2 3 4` give `[1, 1, 0, 0, 2, 2, 1, 1, 1]`, longest up streak 3, longest down streak 2.

### `plotgraph(dates, trend_list, close_prices) -> None`
Draws each day-to-day segment of the close-price line in blue (up), red (down) or grey (unchanged) against real dates, with a legend for all three, and shows the window.

## `test_analysis.py`

Plain `assert` checks, no test framework: `python Scripts/test_analysis.py` prints `all checks passed` or stops at the first failure.
