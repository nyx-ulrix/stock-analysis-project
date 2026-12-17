# Stock Analysis Toolkit

A menu-driven Python console app that loads daily OHLCV stock data from CSV and runs four analyses on it: daily returns statistics, a simple moving average (SMA) chart, a hindsight "max profit" trading simulation, and an up/down trend-run chart. It ships with five years of NVIDIA (NVDA) prices.

Built as a group project for **INF1002 Programming Fundamentals** (group P15-8).

> **Skills demonstrated:** Python 3.10+ (structural pattern matching, modules, classes), `csv` parsing with schema checks, hand-written statistics (mean, median, standard deviation, streaks) without pandas, a greedy local-min/local-max trading algorithm with reinvestment, matplotlib time-series plotting, input validation in an interactive CLI, and a Windows one-click launcher.

![Demo: a scripted run through all four analyses](docs/media/demo.gif)

Full-length video: [docs/media/demo.mp4](docs/media/demo.mp4) (a replay of a real scripted run, rendered by [`docs/make_media.py`](docs/make_media.py)).

## Contents

- [Quick start](#quick-start)
- [Features](#features)
- [Screenshots](#screenshots)
- [Architecture](#architecture)
- [Tech stack](#tech-stack)
- [Project layout](#project-layout)
- [Testing](#testing)
- [Further docs](#further-docs)

## Quick start

**Windows, one click:** install [Python 3.10 or newer](https://www.python.org/downloads/) (tick "Add python.exe to PATH"), then double-click **`Click me to run stock analysis project.bat`**. It installs matplotlib if it is missing and starts the app.

**Any OS, command line:**

```bash
python -m pip install -r requirements.txt
python Scripts/main.py
```

The app works from any folder; it finds `Datasets/` relative to its own location.

A session looks like this:

```text
Available CSV files:
1. NVDA_daily_data.csv
Select a CSV file (1-1): 1
Date Range: 2020-01-02 to 2024-09-27

Analysis Options:
1. Daily Returns Analysis
2. Simple Moving Average (SMA) Analysis
3. Max Profit calculation
4. Upward/Downward Runs Analysis
Select analysis type (1-4): 1
Mean Daily Return: 0.31%
Median Daily Return: 0.33%
Standard Deviation of Daily Returns: 3.44%
...
Would you like to run another analysis? (y/n):
```

## Features

| # | Analysis | What it shows | Output |
|---|----------|---------------|--------|
| 1 | **Daily returns** | Day-over-day % change of the close; mean, median, standard deviation, best and worst day, win rate, longest up and down streaks, cumulative return | Console |
| 2 | **Simple moving average** | Close price with an N-day SMA overlaid (you pick N) | Chart + first 5 SMA values |
| 3 | **Max profit** | Starts with $1,000, buys at every local low and sells at the next local high, reinvesting everything; prints every trade | Console table |
| 4 | **Up/down runs** | Counts up and down days and the longest streak of each; colours each day's segment of the price line blue (up), red (down) or grey (flat) | Chart + counts |

Results on the bundled NVDA data (2 Jan 2020 to 27 Sep 2024, 1,193 trading days):

- Mean daily return 0.31%, standard deviation 3.44%, best day +24.37%, worst day −18.45%
- 650 up days, 540 down days; longest up streak 10 days, longest down streak 7 days
- Buy-and-hold return 1,924%

The max-profit figure (about $31 trillion from $1,000 over 267 trades) is the theoretical ceiling with perfect hindsight, buying at each day's low and selling at a later day's high. It is the classic "best time to buy and sell stock" problem, not a strategy you could trade.

## Screenshots

| Daily returns | Max profit trades |
|---|---|
| ![Daily returns statistics in the console](docs/media/terminal-daily-returns.png) | ![Max profit trade table](docs/media/terminal-max-profit.png) |

| 50-day SMA | Up/down runs |
|---|---|
| ![Close price with a 50-day simple moving average](docs/media/sma.png) | ![Close price coloured by up and down days](docs/media/runs.png) |

## Architecture

```mermaid
flowchart LR
    BAT["Click me to run ... .bat<br/>(installs matplotlib)"] --> MAIN
    CSV[("Datasets/*.csv<br/>Date, Open, High, Low,<br/>Close, Adj Close, Volume")] --> DB
    subgraph Scripts
        MAIN["main.py<br/>menus + input validation"] --> DB["Data_breakdown.py<br/>get_data_tuples()"]
        DB -- "dict of tuples" --> MAIN
        MAIN -->|1| DR["Daily_returns.py"]
        MAIN -->|2| SMA["SMA.py"]
        MAIN -->|3| BS["Buy_Sell_Algorithmn.py<br/>StockTradingAlgorithm"]
        MAIN -->|4| UD["Upward_downward_runs.py"]
    end
    DR --> CON[/"Console output"/]
    BS --> CON
    UD --> CON
    SMA --> PLT[/"matplotlib window"/]
    UD --> PLT
```

`Data_breakdown.get_data_tuples()` reads the chosen CSV once, checks the seven required columns and returns a dictionary of immutable tuples (`dates`, `open_prices`, `high_prices`, `low_prices`, `close_prices`, `adj_close_prices`, `volumes`). Each analysis module takes that dictionary, so adding a fifth analysis means one new module and one menu entry in `main.py`. See [docs/reference.md](docs/reference.md) for every function.

## Tech stack

- **Python 3.10+** (uses `match` / `case` in the runs module)
- **Standard library:** `csv`, `os`, `datetime`; all statistics are computed by hand rather than with pandas or NumPy
- **matplotlib** for the two charts
- **Windows batch** launcher

## Project layout

```text
Click me to run stock analysis project.bat   one-click launcher (Windows)
requirements.txt                              matplotlib
Datasets/NVDA_daily_data.csv                  sample data, Yahoo Finance export format
Scripts/
  main.py                    entry point: dataset picker and analysis menu
  Data_breakdown.py          CSV loader and column check
  Daily_returns.py           option 1
  SMA.py                     option 2
  Buy_Sell_Algorithmn.py     option 3
  Upward_downward_runs.py    option 4
  test_analysis.py           self-check (plain asserts)
docs/
  guide.md                   tutorials, how-to guides, troubleshooting, FAQ
  reference.md               module and function reference
  make_media.py              regenerates docs/media from a scripted run
  media/                     screenshots, demo.mp4, demo.gif
```

## Testing

```bash
python Scripts/test_analysis.py
```

The test checks the daily-return formula, the trend list and streaks against a hand-worked price series, the max-profit trades on a five-day example, and that the runs module and the daily-returns module agree on the NVDA up-day count. It prints `all checks passed`.

## Further docs

- [docs/guide.md](docs/guide.md): tutorials (your first analysis, adding another stock), how-to guides, troubleshooting and FAQ
- [docs/reference.md](docs/reference.md): the CSV format, every module and function, and the algorithms explained
