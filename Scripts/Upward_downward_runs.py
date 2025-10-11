"""
NAME
    Upward_downward_runs - This module calculates the amount of upward and downward trends, consecutive trends and the max value base on the dataset given and plots a graph with colours denoting upward and downward trends.

 FILE
    /Scripts/Upward_downward_runs.py

FUNCTIONS
    up_and_down_trend_cal
    plotgraph

"""
from Data_breakdown import get_data_tuples
import matplotlib.pyplot as plt
import numpy as np
import datetime

def up_and_down_trend_cal(close_prices):
    """
    This function calculates the amount of upward and downward trends, consecutive trends and the max value base on the dataset given.

    The loop ilterate all through all the numbers in closing prices list and does the following bellow 

        it takes the value from close prices and assigns it to the current value and grabs the next price to assign the next value.

            For case 6 and 7, it compares the values with each other if next value is larger than current it is on a upward trend if it's lesser it is on a downward trend,
            so depending on the condition it will add the trend status to trend_list for the graph, streak_count to keep track of the amount consecutive trends 
            and sets the current trend based on trend status so it can be used later to check if it's currently on the same trend.

            For case 1 and 2, it checks if a streak is lost by checking if the current trend is not the same as the previous trend
            then add the trend status to trend_list, sets current trend based on trend status, adds the upward and downward streaks to their own list and resets the streak_count for the next restreak
            if it is also last in the list it will also do the things above to close off and grab the remainding information.

            case 3 4 5 checks if the price stayed the same 
            hen add the trend status to trend_list, sets current trend based on trend status,
            also looks what the prev trend was to append the streak count their respective lists.

    After the loop ends it checks if there is no maxium value in consective streak lists and prints out the results

    Args:
        'close_prices' (tuples): tuples of closing price values.

    Returns:
        'trend_list' (list): list of upward and downward trends including no trend
    """
    trend_list = []
    con_streak_up = []
    con_streak_down = []

    # prev_trend 1 means up and 2 means down 0 means it's a new trend because a streak is lost can also mean means no difference in price
    prev_trend = 0
    current_value = 0.0
    next_value = 0.0
    streak_count = 0

    for i in range(len(close_prices)-1):
        current_value = close_prices[i]
        next_value = close_prices[i+1]
        # compares current price and the next price and decides when a streak is starting,ending,continuing or no difference in price
        match current_value:

            # checking if streak is lost or last in the list
            case current_value if (current_value < next_value and prev_trend == 2) or i==(len(close_prices)-1):
                trend_list.append(1)
                prev_trend = 1
                con_streak_down.append(streak_count)
                streak_count = 1
            case current_value if (current_value > next_value and prev_trend == 1) or i==(len(close_prices)-1):
                trend_list.append(2)
                prev_trend = 2
                con_streak_up.append(streak_count)
                streak_count = 1

            # if the price stayed the same and breaks a streak
            case current_value if (current_value == next_value and prev_trend == 1):
                trend_list.append(0)
                prev_trend = 0
                con_streak_up.append(streak_count)
                streak_count = 0
            case current_value if (current_value == next_value and prev_trend == 2):
                trend_list.append(0)
                prev_trend = 0
                con_streak_down.append(streak_count)
                streak_count = 0
            case current_value if (current_value == next_value and prev_trend == 0):
                prev_trend = 0

            # Compares next and current value
            case current_value if (current_value < next_value):
                trend_list.append(1)
                prev_trend = 1
                streak_count += 1
            case current_value if (current_value > next_value):
                trend_list.append(2)
                prev_trend = 2
                streak_count += 1
  
    #Checks if either streak list is empty and assign a 0 if it is
    if con_streak_up:
        longest_upward_streak = max(con_streak_up)
    else:
        longest_upward_streak=0
    if con_streak_down:
        longest_downward_streak = max(con_streak_down)
    else:
        longest_downward_streak=0

    # Print results
    print("Total number of upward days is %i \n" % trend_list.count(1) +
            "Total number of downward days is %i \n" % trend_list.count(2) +
            "Longest upward streak is %i \n" % longest_upward_streak +
            "Longest downward streak is %i \n" % longest_downward_streak)

    return trend_list


def plotgraph(dates, trend_list, close_prices):

    """
    plotgraph function plots a graph base on upward and downward trend from trend list
    gray for no change, blue for upward, red for downward

    Args: 
        'dates' (tuples): Tuples of date values corresponding to price data.
        'close_prices' (tuples): Tuples of closing price values.
        'trend_list' (list): list of upward and downward trends including no trend

    Returns:
        None
            The function displays a matplotlib plot of up and downward trends and not return any value.
    """

    # Convert tuples to lists for matplotlib compatibility
    dates_list = list(dates)
    close_prices_list = list(close_prices)

    # Split and turn dates information into datatime data type and grab the first and last dates to be used later in to configure date intervals
    dates1 = [str(x).split("-") for x in dates]
    dates_list = [datetime.datetime(int(x[0]),int(x[1]),int(x[2])) for x in dates1]
    start_x= dates_list[0]
    end_x= dates_list[-1]

    # Sets Plot Size
    plt.figure(figsize=(12, 6))

    # Plots from index to index in accordance to Up,Down and No Trend
    for i in range(len(trend_list)):
        if trend_list[i] == 1:
            plt.plot(dates_list[i:i+2], close_prices_list[i:i+2], label='Upward Trend', color="blue", linewidth = 2)
        elif trend_list[i] == 2:
            plt.plot(dates_list[i:i+2], close_prices_list[i:i+2], label='Downward Trend', color="red", linewidth = 2)
        elif trend_list[i] == 0:
            plt.plot(dates_list[i:i+2], close_prices_list[i:i+2], label='No Change', color="grey", linewidth = 2)

    # Sets the day interval to 5
    plt.xticks(np.arange(start_x, end_x, np.timedelta64(5, 'D')))

    # labels the x,y and title of the graph
    plt.xlabel("Dates")
    plt.ylabel("Closing Prices")
    plt.legend(['Downward Trend', 'Upward Trend'])
    plt.title("Up and Down Trend")

    # Display the graph
    plt.show()
