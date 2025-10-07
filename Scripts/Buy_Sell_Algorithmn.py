# requirements
# - Starts with $1000 to spend
# - Can reinvest profits from previous trades
# - Can buy and sell on the same day
# - Multiple transactions allowed

class StockTradingAlgorithm:

    # defines a constructor to store the trading information
    def __init__(self, init_capital=1000):
        # sets the funds taht is available that is  available
        self.init_capital = init_capital
        self.avail_fund = init_capital
        # set portfolio value to the initial point
        self.portfolio_value = init_capital
        # list to store the trade info
        self.trades = []
        # to store the shares and investment amounts
        self.current_shares = 0
        self.current_investment = 0.0

    # arguments are the stock prices and corresponding dates
    def calculate_max_profit(self, prices, dates=None):

        if dates is None:
            dates = [f"Day {i}" for i in range(len(prices))]

        n = len(prices)
        if n < 2:
            return {"final_portfolio_value": self.init_capital, "trades": []}

        # Reset state
        self.trades = []
        self.current_shares = 0
        self.current_investment = 0.0
        self.avail_fund = self.init_capital
        self.portfolio_value = self.init_capital

        i = 0
        while i < n - 1:
            # Find the next local minimum (buy point)
            while i < n - 1 and prices[i] >= prices[i + 1]:
                i += 1

            if i == n - 1:
                break

            buy_day = i
            buy_price = prices[i]

            # Calculate how many shares we can buy with available cash
            max_shares_affordable = int(self.avail_fund / buy_price)

            if max_shares_affordable > 0:
                # Buy shares with available cash
                shares_to_buy = max_shares_affordable
                buy_cost = shares_to_buy * buy_price

                # Update holdings
                self.current_shares = shares_to_buy
                self.current_investment = buy_cost
                self.avail_fund -= buy_cost

                # Find the next local maximum (sell point)
                j = i + 1
                while j < n - 1 and prices[j] <= prices[j + 1]:
                    j += 1

                sell_day = j
                sell_price = prices[j]

                # Calculate profit for this transaction
                profit = shares_to_buy * (sell_price - buy_price)

                # Calculate portfolio value after this trade
                self.avail_fund += shares_to_buy * sell_price
                self.portfolio_value = self.avail_fund

                # Record the trade
                self.trades.append({
                    'buy_day': buy_day,
                    'sell_day': sell_day,
                    'buy_date': dates[buy_day],
                    'sell_date': dates[sell_day],
                    'buy_price': buy_price,
                    'sell_price': sell_price,
                    'shares': shares_to_buy,
                    'profit': profit,
                    'portfolio_value': self.portfolio_value,
                    'avail_fund': self.avail_fund
                })

                # Reset for next trade
                self.current_shares = 0
                self.current_investment = 0.0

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
    # Print a detailed trading summary to console.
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


# argument is the dictionary with the stock information
# Run the trading with provided data in main.py

def run_trading_algorithm(stock_info_dict):
    # Run the trading algorithm and print results.
    # Use pre-processed data instead of reloading
    prices = stock_info_dict['close_prices']
    dates = stock_info_dict['dates']

    # Create trading algorithm instance
    algorithm = StockTradingAlgorithm(init_capital=1000)

    # stores the output from the calculate_max_profit code into a dictionary
    results = algorithm.calculate_max_profit(prices, dates)

    # Add initial capital to results for display
    results['initial_capital'] = algorithm.init_capital

    # Print the results directly
    print_trading_summary(results)
