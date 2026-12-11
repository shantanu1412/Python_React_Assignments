trades = [ 
{"symbol": "INFY", "side": "BUY", "quantity": 10, "price": 1500}, 
{"symbol": "TCS", "side": "BUY", "quantity": 5, "price": 3800}, 
{"symbol": "INFY", "side": "SELL", "quantity": 4, "price": 1550}, 
{"symbol": "WIPRO", "side": "BUY", "quantity": 20, "price": 450}, 
{"symbol": "TCS", "side": "SELL", "quantity": 2, "price": 3900}, 
] 


holdings= {}

for t in trades:
    if t["symbol"] not in holdings:
        holdings[t["symbol"]] = 0
    if t["side"] == "BUY":
        holdings[t["symbol"]] = holdings[t["symbol"]] + t["quantity"]
    else:
        holdings[t["symbol"]] = holdings[t["symbol"]] - t["quantity"]

print("Holdings:", holdings)




def total_buy_value(trades):
       invested= {}
   
       for t in trades:
            symbol = t["symbol"]
            if t["symbol"] not in invested:
            
               invested[symbol] = 0
             
            if t["side"]=="BUY":
                   
                   invested[symbol]+= t["price"]*t["quantity"]

       return invested
           
            
invest = total_buy_value(trades)
print("Investment BUY : ", invest)

#def  calculate_avg_buy_price():

def add_trade(trades):
     print("Entre following Values")  
     symbol = input("Entre symbol").upper()   
     side= input("Entre side").upper()
     quantity = int(input("Entre quantity"))
     price = float(input("Entre price"))

     new_trade = {
          "symbol" : symbol,
          "side" : side,
          "quanantity" : quantity,
          "price" : price
     }
     trades.append(new_trade)

     return trades
while True :

     print("Menu :")
     print("1 : Holdings")
     print("2 : show trades ")
     print("3 : Exit ")

     choice = int(input("Enter Input Choice : "))

     if choice == 1:
          print("Holdings:", holdings)
          
     elif choice == 2:
           add_value = add_trade(trades)
           print(add_value,"and trades",trades) 
           
     elif choice == 3:
          print("than you")
          break
     else :
           

        print("Invalid choice! Please select 1, 2 or 3.")

      
                

    


      


     