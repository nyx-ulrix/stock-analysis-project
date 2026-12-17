"""
Data loading utilities for the Stock Analysis Toolkit.

This module reads a user-selected CSV from the `Datasets` folder and
returns structured OHLCV data as tuples for downstream analyses.

CSV requirements:
- Must contain columns: Date, Open, High, Low, Close, Adj Close, Volume
- File should be placed in `../Datasets` relative to this module
"""

import csv
import os

# used to define the file path for where the datasets are stored
DATASETS_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'Datasets')

# Configuration constants
REQUIRED_COLUMNS = ['Date', 'Open', 'High','Low', 'Close', 'Adj Close', 'Volume']

# Argument is the user input of the CSV file in the Datasets folder
# The function converts the CSV into tuples


def get_data_tuples(filename):
    """Load OHLCV data from a CSV in `Datasets` and return typed tuples.

    Args:
        filename (str): CSV filename located under `../Datasets`.

    Raises:
        FileNotFoundError: If the CSV file does not exist in `Datasets`.
        KeyError: If required columns are missing from the CSV header.

    Returns:
        dict: A dictionary of tuples with keys:
            - 'dates' (tuple[str])
            - 'open_prices' (tuple[float])
            - 'high_prices' (tuple[float])
            - 'low_prices' (tuple[float])
            - 'close_prices' (tuple[float])
            - 'adj_close_prices' (tuple[float])
            - 'volumes' (tuple[int])
    """

    # Construct file path and validate existence
    dataset_path = os.path.join(DATASETS_FOLDER, filename)
    # os.path.exists checks if there is such a path in the code just in case
    if not os.path.exists(dataset_path):
        raise FileNotFoundError(
            f"File '{filename}' not found in Datasets folder")

    # Initialize data containers as tuples
    dates = ()
    open_prices = ()
    high_prices = ()
    low_prices = ()
    close_prices = ()
    adj_close_prices = ()
    volumes = ()

    # Read and process CSV file
    with open(dataset_path, 'r', newline='') as csvfile:
        reader = csv.DictReader(csvfile)

        # check that required columns exist
        if not all(col in reader.fieldnames for col in REQUIRED_COLUMNS):
            raise KeyError(
                f"CSV file must contain columns: {REQUIRED_COLUMNS}")

        # Extract data from each row and convert to tuples
        temp_data = {
            'dates': [],
            'open_prices': [],
            'high_prices': [],
            'low_prices': [],
            'close_prices': [],
            'adj_close_prices': [],
            'volumes': []
        }

        for row in reader:
            # Store data for processing in tuples
            temp_data['dates'].append(row['Date'])
            temp_data['open_prices'].append(float(row['Open']))
            temp_data['high_prices'].append(float(row['High']))
            temp_data['low_prices'].append(float(row['Low']))
            temp_data['close_prices'].append(float(row['Close']))
            temp_data['adj_close_prices'].append(float(row['Adj Close']))
            temp_data['volumes'].append(int(row['Volume']))

        # Converts the lists to tuples
        dates = tuple(temp_data['dates'])
        open_prices = tuple(temp_data['open_prices'])
        high_prices = tuple(temp_data['high_prices'])
        low_prices = tuple(temp_data['low_prices'])
        close_prices = tuple(temp_data['close_prices'])
        adj_close_prices = tuple(temp_data['adj_close_prices'])
        volumes = tuple(temp_data['volumes'])

    # Return data organized in a dictionary with tuples
    return {
        'dates': dates,
        'open_prices': open_prices,
        'high_prices': high_prices,
        'low_prices': low_prices,
        'close_prices': close_prices,
        'adj_close_prices': adj_close_prices,
        'volumes': volumes
    }
