def brokerage(trade_value, rate=0.1, minimum=20): 
    fee = trade_value * rate / 100 
    return max(fee, minimum)


print(brokerage(1500))

print(brokerage(2000,0.30))

print(brokerage(2000,0.30,14))

def trade_summary(quantity, price): 
    value = quantity * price 
    fee = brokerage(value) 
    return value, fee, value + fee 



value , fee , total =trade_summary(20,1500)
print(value)
print(fee)
print(total)


def average_of(*prices): 
    return sum(prices) / len(prices) 

print("*args") 
print(average_of(1500, 1520, 1490)) 

def describe_trade(**details): 
    for key, value in details.items(): 
        print(f"{key}: {value}") 
 
describe_trade(symbol="INFY", side="BUY", quantity=10)