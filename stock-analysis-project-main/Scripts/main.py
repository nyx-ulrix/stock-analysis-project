import os
from Data_breakdown import get_data_arrays
import Buy_Sell_Algorithmn
import Daily_returns
import SMA
import Upward_downward_runs


def get_available_csv_files():
    # Get all CSV files from the Datasets folder.
    try:
        # gets the every csv fromt he datasets folder
        csv_files = [f for f in os.listdir(
            '../Datasets') if f.endswith('.csv')]
        return csv_files
    except FileNotFoundError:
        return []


def display_csv_selection():
    # Display available CSV files and get user selection.
    csv_files = get_available_csv_files()

    if not csv_files:
        print("No CSV files found in the Datasets folder.")
        print("Please add CSV files to the Datasets folder to continue.")
        return None

    print("\nAvailable CSV files:")
    print("=" * 50)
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
    # Display analysis options and get user selection.
    print("\nAnalysis Options:")
    print("=" * 30)
    print("1. Daily Returns Analysis")
    print("2. Simple Moving Average (SMA) Analysis")
    print("3. Buy/Sell Algorithm")
    print("4. Upward/Downward Runs Analysis")

    while True:
        try:
            choice = int(input("\nSelect analysis type (1-4): "))
            if 1 <= choice <= 4:
                return choice
            else:
                print("invalid input lease enter a number between 1 and 4")
        except ValueError:
            print("invalid input")


def run_analysis(choice, data):
    # Run the selected analysis and display results.
    print(f"\n{'='*60}")
    print(
        f"RUNNING ANALYSIS: {['Daily Returns', 'SMA', 'Buy/Sell', 'Upward/Downward Runs'][choice-1]}")
    print(f"{'='*60}")

    if choice == 1:
        # Call Daily Returns script directly
        Daily_returns.analyze_daily_returns(data)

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
        SMA.analyze_sma(data, sma_period)

    elif choice == 3:
        # Call Buy/Sell script directly
        Buy_Sell_Algorithmn.run_trading_algorithm(data)

    elif choice == 4:
        # Call Upward/Downward Runs functions directly
        dates = data['raw_data']['dates']
        close_prices = data['numpy_arrays']['close_prices']

        # Call the trend calculation function
        Upward_downward_runs.up_and_down_trend_cal(
            close_prices)

        # Call the plotting function
        Upward_downward_runs.plotgraph(
            Upward_downward_runs.trend_list, dates ,close_prices)


def main():
    # Main console application.
    print("Stock Analysis Console Application")
    print("=" * 50)

    # Get CSV file selection
    selected_file = display_csv_selection()
    if not selected_file:
        return

    # Load data
    print(f"\nLoading data from {selected_file}...")
    data = get_data_arrays(selected_file)
    print(
        f"Data loaded successfully ({data['summary']['total_records']} records)")
    print(
        f"Date Range: {data['summary']['date_range'][0]} to {data['summary']['date_range'][1]}")

    # Main analysis loop
    while True:
        choice = display_analysis_menu()
        run_analysis(choice, data)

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
