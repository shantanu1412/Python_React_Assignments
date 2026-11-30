print("hello world")
Symbol= "INFY"
price = 1520.50
quantity = 10
print("price is", price)
print("quantity is", quantity)
print("symbol is", Symbol)

#calculation
total = price * quantity
print("total is", total)

print(f"total value of {Symbol} is {total:.2f}")

if(total > 10000):
    print("total is greater than 10000")
else:
    print("total is less than 10000")    

prices = [1500,1520,1330,1540,1590]

for p in prices:
    print(p)


#functions 
def trade_value(price, quantity):
    return price * quantity

print(trade_value(1500, 10))


quan = int(input("Enter quantity: "))