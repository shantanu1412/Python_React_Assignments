from python_day3.bankutils.interest import simple_interest,compound_interest

from bankutils.trede import (
    brokerage,
    net_pnl,
    avg_of,
    describe_trade
)

from tabulate import tabulate

trades = [
    {"symbol": "INFY", "quantity": 100, "buy_price": 100, "sell_price": 110},
    {"symbol": "TCS", "quantity": 100, "buy_price": 1000, "sell_price": 1200},
    {"symbol": "WIPRO", "quantity": 50, "buy_price": 400, "sell_price": 390},
    {"symbol": "RELIANCE", "quantity": 5, "buy_price": 2500, "sell_price": 2600}
]

table_data =[]

for trade in trades:
    gross_value, total_brokerage , net_pl = net_pnl(
        trade["buy_price"],
        trade["sell_price"],
        trade["quantity"]
    )

    table_data.append([
        trade["symbol"],
        trade["buy_price"],
        trade["sell_price"],
        trade["quantity"],
        f"{gross_value:.2f}",
        f"{total_brokerage:.2f}",
        f"{net_pl:.2f}"
            

    ])

    headers = [
    "Symbol",
    "Quantity",
    "Buy Price",
    "Sell Price",
    "Gross P&L",
    "Brokerage",
    "Net P&L"
]


print(tabulate(table_data, headers=headers, tablefmt="grid"))

# Testing avg 
print("\nAverage Price:", avg_of(100, 200, 300))


# Testing describe_trade (**kwargs)
print("\nTrade Description:")
describe_trade(symbol="INFY", quantity=100, buy_price=100, sell_price=110)


# Testing interest functions
print("\nSimple Interest:", simple_interest(10000, 5, 2))
print("Compound Interest:", compound_interest(10000, 5, 2))

