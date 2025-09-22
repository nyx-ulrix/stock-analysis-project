import csv
import os
import numpy as np

#used to define the file path for where the datasets are stored
DATASETS_FOLDER = '../Datasets'

#Configuration constants
REQUIRED_COLUMNS = ['Date', 'Open', 'High',
                    'Low', 'Close', 'Adj Close', 'Volume']

#Argument is the user input of the CSV file in the Datasets folder
#The function converts the csv into arrays


def load_stock_data(filename):
    """
    error handling
        FileNotFoundError:if the user inputs a file name that doesnt exist
        KeyError if the CSV file doesn't have the required data
    """
    #Construct file path and validate existence
    dataset_path = DATASETS_FOLDER + '/' + filename
    #os.path.exists checks if there is such a path in the code just in case
    if not os.path.exists(dataset_path):
        raise FileNotFoundError(
            f"File '{filename}' not found in Datasets folder")

    #Initialize data containers as tuples
    dates = ()
    open_prices = ()
    high_prices = ()
    low_prices = ()
    close_prices = ()
    adj_close_prices = ()
    volumes = ()

    #Read and process CSV file
    with open(dataset_path, 'r', newline='') as csvfile:
        reader = csv.DictReader(csvfile)

        #check that required columns exist
        if not all(col in reader.fieldnames for col in REQUIRED_COLUMNS):
            raise KeyError(
                f"CSV file must contain columns: {REQUIRED_COLUMNS}")

        #Extract data from each row and convert to tuples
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
            #Store as string for numpy conversion
            temp_data['dates'].append(row['Date'])
            temp_data['open_prices'].append(float(row['Open']))
            temp_data['high_prices'].append(float(row['High']))
            temp_data['low_prices'].append(float(row['Low']))
            temp_data['close_prices'].append(float(row['Close']))
            temp_data['adj_close_prices'].append(float(row['Adj Close']))
            temp_data['volumes'].append(int(row['Volume']))

        #Converts teh lists to tuples
        dates = tuple(temp_data['dates'])
        open_prices = tuple(temp_data['open_prices'])
        high_prices = tuple(temp_data['high_prices'])
        low_prices = tuple(temp_data['low_prices'])
        close_prices = tuple(temp_data['close_prices'])
        adj_close_prices = tuple(temp_data['adj_close_prices'])
        volumes = tuple(temp_data['volumes'])

    #format the date and time
    dates_array = np.array(dates, dtype='datetime64[D]')
    #float32 for memory efficiency instead of regular float as there is no need for such high accuracy for the details as prices only goes up to two decimal points
    open_prices_array = np.array(open_prices, dtype=np.float32)
    high_prices_array = np.array(high_prices, dtype=np.float32)
    low_prices_array = np.array(low_prices, dtype=np.float32)
    close_prices_array = np.array(close_prices, dtype=np.float32)
    adj_close_prices_array = np.array(adj_close_prices, dtype=np.float32)
    volumes_array = np.array(volumes, dtype=np.int32)

    #Return data organized in a dictionary with tuples and numpy arrays
    return {
        'raw_data': {
            'dates': dates,
            'open_prices': open_prices,
            'high_prices': high_prices,
            'low_prices': low_prices,
            'close_prices': close_prices,
            'adj_close_prices': adj_close_prices,
            'volumes': volumes
        },
        'numpy_arrays': {
            'dates': dates_array,
            'open_prices': open_prices_array,
            'high_prices': high_prices_array,
            'low_prices': low_prices_array,
            'close_prices': close_prices_array,
            'adj_close_prices': adj_close_prices_array,
            'volumes': volumes_array
        }
    }


#argument is the user input of the CSV file in the Datasets folder
#returns teh data in a dictionary format so that the user can access it easily
def get_data_arrays(filename):

    #Load data using the load_stock_data function
    data = load_stock_data(filename)

    #Return as dictionary for key-based access
    return {
        'raw_data': data['raw_data'],
        'numpy_arrays': data['numpy_arrays'],
        'summary': {
            'total_records': len(data['raw_data']['dates']),
            'date_range': (data['raw_data']['dates'][0], data['raw_data']['dates'][-1]),
            'columns': list(data['raw_data'].keys())
        }
    }

#prompts userinput to ask for which csv dataset to use


def get_user_filename():

    #Get available CSV files
    try:
        csv_files = [f for f in os.listdir(
            DATASETS_FOLDER) if f.endswith('.csv')]
    except FileNotFoundError:
        csv_files = []

    #Return first available CSV file if any exist
    if csv_files:
        return csv_files[0]
    else:
        return None


#Main execution - Interactive mode
if __name__ == "__main__":
    #Get user input (includes file display)
    filename = get_user_filename()

    #Load and display data if valid filename provided
    if filename:
        try:
            data_arrays = get_data_arrays(filename)
        except Exception as e:
            pass  #Silent error handling for streamlit integration
