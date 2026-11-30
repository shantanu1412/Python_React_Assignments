

stock = [1500,1520,1490,1535,1510]

for i in range(len(stock)):

    
    print(f"Day{i+1}: {stock[i]}")
    


def calculate_avg(stock):
    total = 0
    for s in stock:
        total += s
    avg = total / len(stock)
    return avg

avg_price = calculate_avg(stock)
print(f"Average price is {avg_price:.2f}")