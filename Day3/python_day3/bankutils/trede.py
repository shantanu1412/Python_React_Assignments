def brokerage(trade_value, rate=0.1): 
    """
    Calculate brokerage with minimum charge of 20.
    """
    fee = trade_value * rate / 100 
    return max(fee, 20)

def net_pnl(buy_price,sell_price,quantity,brokerage_rate =0.1):
    """calculate gross profit and loss and total brokarage and net p&l"""

    buy_value = buy_price*quantity
    sell_value = sell_price*quantity

    gross_value = sell_value - buy_value

    buy_brokarage = buy_value*brokerage_rate
    sell_brokarage = sell_value*brokerage_rate

    buy_brokerage = brokerage(buy_value, brokerage_rate)
    sell_brokerage = brokerage(sell_value, brokerage_rate)

    total_brokerage = buy_brokerage + sell_brokerage

    net_profit = gross_value - total_brokerage

    return gross_value,total_brokerage,net_profit




def avg_of(*prices):
    """calculate average of multiple prices"""
    return sum(prices)/len(prices)


def describe_trade(**details):
    for key , value in details.items():
        print(key ,":", value)



