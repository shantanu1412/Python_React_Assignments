
# //level 1 
def brokerage(trade_value, rate=0.1, minimum=20): 
    fee = trade_value * rate / 100 
    return max(fee, minimum)


def simple_intrest(principal,rate,years):
    return principal*rate*years

def compound_intrest(principal, rate, years, times_per_year=1):
    rate_percent = rate / 100
    final_amt = principal*((1 + rate_percent / times_per_year) ** (times_per_year * years))
    return final_amt


print(brokerage(2000,0.30,14))

print(simple_intrest(10000,8,3))

print(compound_intrest(10000,8,3))
