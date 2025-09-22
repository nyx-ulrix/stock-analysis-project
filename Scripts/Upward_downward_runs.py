# Upward & downward runs detection (with price and runs highlighted on a graph)
from Data_breakdown import get_data_arrays
import matplotlib.pyplot as plt

data = get_data_arrays('NVDA_daily_data.csv')
dates = data['raw_data']['dates']
close_prices = data['numpy_arrays']['close_prices']
price_and_trend = []
trend_list = []
con_streak_up = []
con_streak_down = []
value1 = 0.0
value2 = 0.0
stored_index = 0
trend_count = 0
# i change this to use an integer cos it compares faster in runtime than comparing string
# 0 means down 2 means up and 1 means its gonna start a new streak
current_trend = 1


def up_and_down_trend_cal(dates, close_prices):

    for i in range(len(close_prices)):
        value1 = i
        stored_index += 1
        if stored_index == 2:
            value2 = i
            match value1:
                # Starting new streak
                case v1 if (v1 < value2) and (current_trend == 1):
                    trend_list.append("up")
                    current_trend = 2
                    trend_count += 1
                case v1 if (v1 > value2) and (current_trend == 1):
                    trend_list.append("down")
                    current_trend = 0
                    trend_count += 1
                # Checking if it's a streak
                case v1 if (v1 < value2) and (current_trend == 2):
                    trend_list.append("up")
                    current_trend = 2
                    trend_count += 1
                case v1 if (v1 > value2) and (current_trend == 0):
                    trend_list.append("down")
                    current_trend = 0
                    trend_count += 1
                # Checking if streak is lost
                case v1 if (v1 < value2) and (current_trend == 0):
                    trend_list.append("down")
                    current_trend = 1
                    con_streak_down.append(trend_count)
                    trend_count = 0
                case v1 if (v1 > value2) and (current_trend == 2):
                    trend_list.append("up")
                    current_trend = 1
                    con_streak_up.append(trend_count)
                    trend_count = 0
            # what is this duplicate
            value1 = 1
            value1 = value2
    price_and_trend = list(zip(trend_list, close_prices))
    return (price_and_trend)
    # this code isnt being run btw
    print("Total number of upward days is %i \n," % trend_list.count("up") +
          "Total number of downward days is %i \n," % trend_list.count("down") +
          "Longest upward streak is %i \n" % max(con_streak_up) +
          "Longest downward streak is %i \n" % max(con_streak_down))


def plotgraph(trend_list, price_and_trend):

    plt.plot(range(len(trend_list, price_and_trend)))
    # Set x-Axis Tick Labels to as the tuple
    plt.yticks(range(len(price_and_trend)))
    # Add Labels and Title
    plt.xlabel("Dates")
    plt.ylabel("Closing prices")
    plt.title("Up and Down Trend")
    # Plot Graph
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    # youre not passing in the values btw
    up_and_down_trend_cal()
    plotgraph()
