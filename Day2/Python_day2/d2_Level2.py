
trades = [ 
{"symbol": "INFY", "side": "BUY", "quantity": 10, "price": 1500}, 
{"symbol": "TCS", "side": "BUY", "quantity": 5, "price": 3800}, 
{"symbol": "INFY", "side": "SELL", "quantity": 4, "price": 1550}, 
{"symbol": "WIPRO", "side": "BUY", "quantity": 20, "price": 450}, 
{"symbol": "TCS", "side": "SELL", "quantity": 2, "price": 3900}, 
] 


def calculate_trade_value(trade,side):
    total_value = 0;
    if side =="BUY":
        for t in trade:
            if t["side"] == "BUY":
                total_value += t["quantity"] * t["price"]
    else:
        for t in trade:
            if t["side"]== "SELL":
                total_value += t["quantity"] * t["price"]

    return total_value


def highest_trade(trade):
    highest = trade[0]
    for t in trade:
        if t["quantity"] * t["price"] > highest["quantity"] * highest["price"]:
            highest = t
    return highest


def unique_symbols(trades):
    symbols = set()
    for t in trades:
        symbols.add(t["symbol"])
    return symbols

total_buy_value = calculate_trade_value(trades, "BUY")
total_sell_value = calculate_trade_value(trades, "SELL")
print("Total value of buy trades:", total_buy_value)
print("Total value of sell trades:", total_sell_value)
print("Unique symbols:", unique_symbols(trades))
print("Highest trade:", highest_trade(trades))