

Watchlist= ["INFY", "TCS", "WIPRO"]
print(Watchlist)
Watchlist.append("HCL")
Watchlist.insert(1,"HDFC")
Watchlist.remove("WIPRO")

print(len(Watchlist))
print(Watchlist)
print(Watchlist[0])
print(sorted(Watchlist))

trade = ("TCS", "buy" , 10 , 1200) #tuple

print(trade)
print(trade[0],trade[3])

symbols = {"INFY", "TCS", "INFY","HDFC"} 
print(symbols)
print(symbols.add("Thiqloud"))
print(symbols)

dict = {"INFY": 1520.50, "TCS": 3200.50, "HDFC": 2500.50}
print(dict) 
print(dict["INFY"])
dict["TCS"] = 3340.90
print(dict.get("TCS"))

trade1= [
    {"symbol": "INFY", "side": "buy", "price": 1520.50, "quantity": 10},
    {"symbol": "TCS", "side": "sell", "price": 3340.90, "quantity": 5}
]

print(trade1)
print(trade1[0]["side"])

for t in trade1: 
    print(t["symbol"], t["quantity"] * t["price"])


#comperhension
prices = [1500,1520,1330,1540,1590]
with_tax = [p*0.18 + p for p in prices] 

expensive = [ p for p in prices if p >1350]

values = {t["symbol"]: t["quantity"] * t["price"] for t in trade1}

print(with_tax)
print(expensive)
print(values)


trades = [
    {"symbol": "TCS", "quantity": 10, "price": 1500},
    {"symbol": "INFY", "quantity": 5, "price": 1800},
    {"symbol": "WIPRO", "quantity": 8, "price": 500},
    {"symbol": "HDFC", "quantity": 4, "price": 1600}
]

sorted_trades =  sorted(
    trades,
    key = lambda t:  t["price"],
    reverse = True
)

print(sorted_trades)