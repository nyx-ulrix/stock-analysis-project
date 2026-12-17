"""
Console entrypoint for the Stock Analysis Toolkit.

How to run:
- Ensure your CSV files are in the `Datasets` folder (one level up from `Scripts`).
- From the `Scripts` directory, run the application:
    Windows PowerShell:
        python .\main.py

What it does:
- Lists available CSV files in `Datasets` and lets you select one
- Loads the file and shows the date range
- Lets you choose an analysis:
  1) Daily Returns, 2) SMA, 3) Max Profit Calculation, 4) Up/Down Runs
"""

import os
from Data_breakdown import get_data_tuples, DATASETS_FOLDER
import Buy_Sell_Algorithmn
import Daily_returns
import SMA
import Upward_downward_runs


def get_available_csv_files():
    """Return a list of `.csv` filenames found in the `../Datasets` folder.
    Returns:
        list[str]: Filenames (no paths) for CSVs discovered. Empty if folder is missing.
    """
    try:
        csv_files = sorted(f for f in os.listdir(
            DATASETS_FOLDER) if f.endswith('.csv'))
        return csv_files
    except FileNotFoundError:
        return []


def display_csv_selection():
    """Print available CSVs and prompt the user to select one.
    Returns:
        str | None: The selected filename, or None if no CSVs found.
    """
    csv_files = get_available_csv_files()

    if not csv_files:
        print("No CSV files found in the Datasets folder.")
        return None

    print("\nAvailable CSV files:\n")
    for i, file in enumerate(csv_files, 1):
        print(f"{i}. {file}")

    while True:
        try:
            choice = int(input(f"\nSelect a CSV file (1-{len(csv_files)}): "))
            if 1 <= choice <= len(csv_files):
                selected_file = csv_files[choice - 1]
                print(f"Selected: {selected_file}")
                return selected_file
            else:
                print(
                    f"invalid input please enter a number between 1 and {len(csv_files)}")
        except ValueError:
            print("invalid input")


def display_analysis_menu():
    """Show analysis menu and return a validated user choice (1-4)."""
    print("\nAnalysis Options:\n")
    print("1. Daily Returns Analysis")
    print("2. Simple Moving Average (SMA) Analysis")
    print("3. Max Profit calculation")
    print("4. Upward/Downward Runs Analysis")

    while True:
        try:
            choice = int(input("\nSelect analysis type (1-4): "))
            if 1 <= choice <= 4:
                return choice
            else:
                print("invalid input please enter a number between 1 and 4")
        except ValueError:
            print("invalid input")


def run_analysis(choice, stock_info_dict):
    """runs the script for the corresponding function to the users selection

    Args:
        choice (int): Menu selection 1-4.
        stock_info_dict (dict): Parsed OHLCV data returned by `get_data_tuples`.
    """
    print(f"\n{'='*60}")
    print(
        f"RUNNING ANALYSIS: {['Daily Returns', 'SMA', 'Buy/Sell', 'Upward/Downward Runs'][choice-1]}")
    print(f"{'='*60}")

    if choice == 1:
        # Call Daily Returns script directly
        Daily_returns.analyze_daily_returns(stock_info_dict)

    elif choice == 2:
        # Call SMA script directly
        while True:
            try:
                sma_period = int(input("Enter SMA period: "))
                if sma_period > 0:
                    break
                else:
                    print("Please enter a positive integer.")
            except ValueError:
                print("Invalid input. Please enter a positive integer.")
        SMA.analyze_sma(stock_info_dict, sma_period)

    elif choice == 3:
        # Call Buy/Sell script directly
        Buy_Sell_Algorithmn.run_trading_algorithm(stock_info_dict)

    elif choice == 4:
        # Call Upward/Downward Runs functions directly
        dates = stock_info_dict['dates']
        close_prices = stock_info_dict['close_prices']

        # Call the trend calculation function
        trend_list = Upward_downward_runs.up_and_down_trend_cal(close_prices)

        # Call the plotting function
        Upward_downward_runs.plotgraph(dates, trend_list, close_prices)


def main():
    """Main console workflow: select dataset, run analyses, and loop until exit."""
    print("Stock Analysis Console Application")
    print("=" * 50)

    # Get CSV file selection
    selected_file = display_csv_selection()
    if not selected_file:
        return

    # Load data
    print(f"\nLoading data from {selected_file}...")
    stock_info_dict = get_data_tuples(selected_file)
    print(
        f"Date Range: {stock_info_dict['dates'][0]} to {stock_info_dict['dates'][-1]}")

    # Main analysis loop
    while True:
        choice = display_analysis_menu()
        run_analysis(choice, stock_info_dict)

        # Ask if user wants to continue
        print(f"\n{'='*60}")
        continue_choice = input(
            "Would you like to run another analysis? (y/n): ").lower().strip()

        if continue_choice == 'y' or continue_choice == 'yes':
            continue
        else:
            break

    print("\nThank you for using the Stock Analysis Console!")


if __name__ == "__main__":
    main()
