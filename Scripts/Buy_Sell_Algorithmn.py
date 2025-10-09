"""
Buy/Sell Trading Algorithm Module

This module implements an automated trading algorithm that attempts to maximize profits
by buying at local price minima (lows) and selling at local price maxima (highs).

The algorithm uses a trend-following strategy that:
- Identifies the lowest price in the the dataset while iterating through
- Buys shares at the day's lowest price
- Identifies highest price using high prices for trend detection  
- Sells all shares at the day's highest price 
- Reinvests all profits into subsequent trades
- Maintains detailed records of all trading activity

Requirements:
- Starts with $1000 to spend (configurable)
- Can reinvest profits from previous trades
- Can buy and sell on the same day
- Multiple transactions allowed

"""

import numpy as np

class StockTradingAlgorithm:
    """
    A trading algorithm class that implements buy-low, sell-high strategy.
    
    This class manages trading state and executes a momentum-based trading algorithm
    that attempts to maximize profits by identifying and trading on price trends.
    
    Attributes:
        init_capital (float32): Initial capital for trading (default: 1000.0)
        avail_fund (float32): Current available cash for trading
        portfolio_value (float32): Total current portfolio value
        trades (list): List of completed trade dictionaries
        current_shares (int): Number of shares currently held
        current_investment (float32): Amount invested in current position
    """

    def __init__(self, init_capital=1000):
        """
        Initialize the trading algorithm with starting capital.
        
        Args:
            init_capital (int or float): Initial capital amount (default: 1000)
        """
        # sets the funds taht is available that is  available
        self.init_capital = np.float32(init_capital)
        self.avail_fund = np.float32(init_capital)
        # set portfolio value to the initial point
        self.portfolio_value = np.float32(init_capital)
        # list to store the trade info
        self.trades = []
        # to store the shares and investment amounts
        self.current_shares = 0
        self.current_investment = np.float32(0.0)

    def calculate_max_profit(self, stock_data, dates=None):
        """
        Execute the trading algorithm to maximize profits from price movements.
        
        This method implements a trend-following algorithm that:
        1. Identifies when the price is the lowest (buy points) using low prices and buys shares at the day's low price
        2. Identifies when the price is at its highest (sell points) using high prices and sells all shares at the day's high price
        
        arguments
            stock_data (dict): Dictionary containing OHLC price data with keys:
                - 'open_prices': List of opening prices
                - 'high_prices': List of high prices
                - 'low_prices': List of low prices
                - 'close_prices': List of closing prices
                - dates (list, optional): List of date strings corresponding to price data.
                                        If None, generates default "Day X" labels.
        returns:
            dict: Trading results containing:
                - 'final_portfolio_value': Final portfolio value after all trades
                - 'trades': List of trade dictionaries with detailed trade information
        """

        if dates is None:
            dates = [f"Day {i}" for i in range(len(stock_data['close_prices']))]

        n = len(stock_data['close_prices'])
        if n < 2:
            return {"final_portfolio_value": self.init_capital, "trades": []}

        # Reset state
        self.trades = []
        self.current_shares = 0
        self.current_investment = np.float32(0.0)
        self.avail_fund = self.init_capital
        self.portfolio_value = self.init_capital

        i = 0
        while i < n - 1:
            # Find the next local minimum (buy point) using low prices for trend detection
            while i < n - 1 and stock_data['low_prices'][i] >= stock_data['low_prices'][i + 1]:
                i += 1

            if i == n - 1:
                break

            buy_day = i
            # Use the low price for buying
            buy_price = stock_data['low_prices'][i]

            # Calculate how many shares we can buy with available cash
            max_shares_affordable = int(self.avail_fund / buy_price)

            if max_shares_affordable > 0:
                # Buy shares with available cash
                buy_cost = np.float32(max_shares_affordable * buy_price)

                # Update holdings
                self.current_shares = max_shares_affordable
                self.current_investment = buy_cost
                self.avail_fund -= buy_cost

                # Find the next local maximum (sell point) using high prices for trend detection
                j = i + 1
                while j < n - 1 and stock_data['high_prices'][j] <= stock_data['high_prices'][j + 1]:
                    j += 1

                sell_day = j
                # Use the high price for selling
                sell_price = stock_data['high_prices'][j]

                # Calculate profit for this transaction
                profit = np.float32(max_shares_affordable * (sell_price - buy_price))

                # Calculate portfolio value after this trade
                self.avail_fund += np.float32(max_shares_affordable * sell_price)
                self.portfolio_value = self.avail_fund

                # Record the trade
                self.trades.append({
                    'buy_day': buy_day,
                    'sell_day': sell_day,
                    'buy_date': dates[buy_day],
                    'sell_date': dates[sell_day],
                    'buy_price': np.float32(buy_price),
                    'sell_price': np.float32(sell_price),
                    'shares': max_shares_affordable,
                    'profit': profit,
                    'portfolio_value': self.portfolio_value,
                    'avail_fund': self.avail_fund
                })

                # Reset for next trade
                self.current_shares = 0
                self.current_investment = np.float32(0.0)

                i = j + 1
            else:
                i += 1

        # returns a dicitonary
        return {
            # portfolio value
            "final_portfolio_value": self.portfolio_value,
            # list of trades
            "trades": self.trades
        }

def print_trading_summary(results):
    """
    Print a detailed trading summary to the console.
    Displays comprehensive trading statistics including:
    - Initial and final portfolio values
    - Total profit/loss and return percentage
    - Detailed table of all individual trades
     
    Arguments
        results (dict): Trading results from calculate_max_profit method.
                       Must contain 'final_portfolio_value', 'initial_capital',
                       and 'trades' keys.
    """
    if not results or not results.get("trades"):
        print("No trading data available.")
        return

    print(f"\nTrading Algorithm Summary:")
    print(f"{'='*50}")
    print(f"Initial Capital: ${results.get('initial_capital', 1000):,.2f}")
    print(
        f"Final Portfolio Value: ${results.get('final_portfolio_value', 0):,.2f}")

    total_profit = results.get(
        'final_portfolio_value', 0) - results.get('initial_capital', 1000)
    print(f"Total Profit: ${total_profit:,.2f}")
    print(
        f"Return: {(total_profit / results.get('initial_capital', 1000)) * 100:.2f}%")

    print(f"\nTrade Details ({len(results['trades'])} trades):")
    print(f"{'='*80}")
    print(f"{'Trade':<6} {'Buy Day':<8} {'Sell Day':<9} {'Buy Date':<12} {'Sell Date':<12} {'Buy Price':<10} {'Sell Price':<11} {'Shares':<8} {'Profit':<12}")
    print(f"{'-'*80}")

    for i, trade in enumerate(results['trades'], 1):
        print(
            f"{i:<6} {trade['buy_day']:<8} {trade['sell_day']:<9} "
            f"{trade['buy_date']:<12} {trade['sell_date']:<12} "
            f"{trade['buy_price']:<10.2f} {trade['sell_price']:<11.2f} "
            f"{trade['shares']:<8} {trade['profit']:<12.2f}"
        )


def run_trading_algorithm(stock_info_dict):
    """
    Execute the complete trading algorithm workflow.
    
    This function serves as the main function taht calls the trading algorithm and is only called in the main.py script
    
    arguments:
        stock_info_dict (dict): Dictionary containing processed stock data with keys:
            - 'dates': tuple of dates as strings
            - 'open_prices': tuple of opening prices
            - 'high_prices': tuple of high prices
            - 'low_prices': tuple of low prices
            - 'close_prices': tuple of closing prices
            - 'adj_close_prices': tuple of adjusted closing prices
            - 'volumes': tuple of trading volumes
    """
    dates = stock_info_dict['dates']

    # Create trading algorithm instance
    algorithm = StockTradingAlgorithm(init_capital=np.float32(1000))

    # stores the output from the calculate_max_profit code into a dictionary
    # Pass the entire stock_info_dict which contains all OHLC data
    results = algorithm.calculate_max_profit(stock_info_dict, dates)

    # Add initial capital to results for display
    results['initial_capital'] = algorithm.init_capital

    # Print the results directly
    print_trading_summary(results)
