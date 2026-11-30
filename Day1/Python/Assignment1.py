

principal_amt = int(input("Enter principal amount: "))
rate = float(input("Enter rate of interest: "))
year = float(input("Enter time period: "))

def calculate_simple_interest(principal, rate, time):
    return (principal * rate * time) / 100

#Simple_intrest = (principal_amt * rate * year) / 100
final_amt = calculate_simple_interest(principal_amt, rate, year)
print("Simple interest is", final_amt)
