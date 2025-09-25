# Upward & downward runs detection (with price and runs highlighted on a graph)
from Data_breakdown import get_data_tuples
import matplotlib.pyplot as plt


def up_and_down_trend_cal(close_prices):
    # Current_trend 1 means up and 2 means down 0 means no difference in price
    trend_list = []
    con_streak_up = []
    con_streak_down = []
    current_value = 0.0
    next_value = 0.0
    trend_count = 0
    # Current_trend 1 means up and 2 means down 0 means it's a new trend because a streak is lost
    current_trend = 0
    for i in range(len(close_prices)):
        next_value = close_prices[i]
        # print("One "+str(current_value)+" Two "+str(next_value)+" Current trend "+ current_trend)
        # print(trend_count)
        # Compares current price and the next price and decides when a streak is starting,ending,continuing or no difference in price
        match current_value:
            # Starting new streak if current trend is 0
            case c1 if (c1 < next_value) and (current_trend == 0):
                trend_list.append(1)
                current_trend = 1
                trend_count += 1
            case c1 if (c1 > next_value) and (current_trend == 0):
                trend_list.append(2)
                current_trend = 2
                trend_count += 1
            # Checking if it's on a streak based on current_trend
            case c1 if (c1 < next_value) and (current_trend == 1):
                trend_list.append(1)
                current_trend = 1
                trend_count += 1
            case c1 if (c1 > next_value) and (current_trend == 2):
                trend_list.append(2)
                current_trend = 2
                trend_count += 1
            # Checking if streak is lost or last in the list
            case c1 if (c1 < next_value) and (current_trend == 2) or (i == len(close_prices)):
                trend_list.append(1)
                current_trend = 0
                con_streak_down.append(trend_count)
                trend_count = 0
            case c1 if (c1 > next_value) and (current_trend == 1) or (i == len(close_prices)):
                trend_list.append(2)
                current_trend = 0
                con_streak_up.append(trend_count)
                trend_count = 0
            # If The price stayed the same
            case c1 if (c1 == next_value) and (current_trend == 1):
                trend_list.append(0)
                current_trend = 0
                con_streak_up.append(trend_count)
                trend_count = 0
            case c1 if (c1 == next_value) and (current_trend == 2):
                trend_list.append(0)
                current_trend = 0
                con_streak_down.append(trend_count)
                trend_count = 0
        # assigns the current price so it can be compared to next_value when it loops again
        current_value = next_value

    # gives an error if con_streaks is empty, i made it check if it is empty,might make this better.
    if not con_streak_up:
        print("Total number of upward days is %i \n" % trend_list.count(1) +
              "Total number of downward days is %i \n" % trend_list.count(2) +
              "Longest upward streak is %i \n" % 0 +
              "Longest downward streak is %i \n" % max(con_streak_down))
    elif not con_streak_down:
        print("Total number of upward days is %i \n" % trend_list.count(1) +
              "Total number of downward days is %i \n" % trend_list.count(2) +
              "Longest upward streak is %i \n" % max(con_streak_up) +
              "Longest downward streak is %i \n" % 0)
    else:
        print("Total number of upward days is %i \n" % trend_list.count(1) +
              "Total number of downward days is %i \n" % trend_list.count(2) +
              "Longest upward streak is %i \n" % max(con_streak_up) +
              "Longest downward streak is %i \n" % max(con_streak_down))
    return trend_list


def plotgraph(dates, trend_list, close_prices):
    # plot price based on increase or decrease in price
    # 0 means no change 1 means increase 2 means decrease
    # gray for no change blue for increase red for decrease
    # Convert tuples to lists for matplotlib compatibility
    dates_list = list(dates)
    close_prices_list = list(close_prices)

    for i in range(len(trend_list)):
        if trend_list[i] == 1:
            plt.plot(dates_list[i-1:i+1], close_prices_list[i -
                     1:i+1], label='Price', color="blue", linewidth=2)
        elif trend_list[i] == 2:
            plt.plot(dates_list[i-1:i+1], close_prices_list[i -
                     1:i+1], label='Price', color="red", linewidth=2)
        elif trend_list[i] == 0:
            plt.plot(dates_list[i-1:i+1], close_prices_list[i -
                     1:i+1], label='Price', color="gray", linewidth=2)
    # labels the x,y and title of the graph
    plt.xlabel("Dates")
    plt.ylabel("Closing prices")
    plt.title("Up and Down Trend")

    # Shows Graph
    plt.show()
