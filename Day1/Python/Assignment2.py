stock_symbol = input("Enter stock symbol: ")
quantity = int(input("Enter quantity: "))
price = float(input("Enter price: "))

def trade_value(price, quantity):
    return price * quantity

total_value = trade_value(price, quantity)

brokrage = 0.1*total_value

total_amt = total_value + brokrage

print("Summary : -")
print(f"Stock symbol is {stock_symbol}")
print(f"Quantity is {quantity}")
print(f"Price is {price:.2f}")
print(f"Total value of {stock_symbol} is {total_value:.2f}")
print(f"Total amount including brokerage is {total_amt:.2f}")
