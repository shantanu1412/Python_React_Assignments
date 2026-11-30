buy_price = float(input("Enter buy price: "))
sell_price = float(input("Enter sell price: "))
quantity = int(input("Enter quantity: "))

def calculate_profit_loss(buy_price, sell_price, quantity):
    if sell_price > buy_price:
        profit = (sell_price - buy_price) * quantity
        return profit, "profit"
    elif sell_price < buy_price:
        loss = (buy_price - sell_price) * quantity
        return loss, "loss"
    else:
        return 0, "no profit no loss"


analysis = calculate_profit_loss(buy_price, sell_price, quantity)
print(analysis)  