class Security:
    def __init__(self, symbol, quantity, price):
        self.symbol = symbol
        self.quantity = quantity
        self.price = price

    def __str__(self):
        return f"Security: {self.symbol}"


class Equity(Security):
    def market_value(self):
        return self.quantity * self.price

    def __str__(self):
        return f"Equity: {self.symbol}, Quantity: {self.quantity}, Price: {self.price}"


class Bond(Security):
    def __init__(self, symbol, quantity, price, coupon_rate):
        super().__init__(symbol, quantity, price)
        self.coupon_rate = coupon_rate

    def annual_interest(self):
        return self.quantity * self.price * self.coupon_rate / 100

    def __str__(self):
        return f"Bond: {self.symbol}, Quantity: {self.quantity}, Price: {self.price}, Coupon Rate: {self.coupon_rate}%"


equity = Equity("INFY", 10, 1520.5)
bond = Bond("GSEC", 100, 1000, 7)

print(equity)
print("Market Value:", equity.market_value())

print(bond)
print("Annual Interest:", bond.annual_interest())