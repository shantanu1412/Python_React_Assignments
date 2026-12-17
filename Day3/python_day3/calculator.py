from bankutils.interest import simple_interest, compound_interest
from bankutils.trede import brokerage, net_pnl


def read_pos_number(prompt):
    """read positive number which will keep ask util number greater than 0"""


    while True:

        try:
            number = float(input(prompt))

            if number> 0:
                return number

            print("entre positive number")

        except:
            print("invalid number")



def interest_calculator():

    principal = read_pos_number("Enter principal amount: ")
    rate = read_pos_number("Enter interest rate (%): ")
    time = read_pos_number("Enter time (years): ")

    simple = simple_interest(principal,rate,time)
    compound = compound_interest(principal,rate,time)

    print(f"\nSimple Interest: {simple:.2f}")
    print(f"Compound Interest: {compound:.2f}")


def trade_cost_calculator():
    buy_price = read_pos_number("Enter buy price: ")
    sell_price = read_pos_number("Enter sell price: ")
    quantity = read_pos_number("Enter quantity: ")

    buy_value = buy_price * quantity
    sell_value = sell_price * quantity

    buy_fee = brokerage(buy_value)
    sell_fee = brokerage(sell_value)

    total_brokerage = buy_fee + sell_fee

   
    print(f"\nBuy Trade Value: {buy_value:.2f}")
    print(f"Sell Trade Value: {sell_value:.2f}")
    print(f"Buy Brokerage: {buy_fee:.2f}")
    print(f"Sell Brokerage: {sell_fee:.2f}")
    print(f"\nTotal brokerage: {total_brokerage:.2f}")



def pnl_calculator():
    buy_price = read_pos_number("Enter buy price: ")
    sell_price = read_pos_number("Enter sell price: ")
    quantity = read_pos_number("Enter quantity: ")


    gross, total_brokerage,net_value = net_pnl(
        buy_price,
        sell_price,
        quantity
    )

    print(f"\nGross P&L: {gross:.2f}")
    print(f"Total Brokerage: {total_brokerage:.2f}")
    print(f"Net P&L: {net_value:.2f}")


def  main():

    while True:    

        print("\n========== TRADE CALCULATOR ==========")
        print("1. Interest Calculator")
        print("2. Trade Cost Calculator")
        print("3. P&L Calculator")
        print("4. Exit")

        choice = input("Entere Choice").strip()


        if choice == "1":
            interest_calculator()

        elif choice == "2":
            trade_cost_calculator()

        elif choice == "3":
            pnl_calculator()

        elif choice == "4":
            print("Thank you for using Trade Calculator!")
            break

        else:
            print("Invalid menu choice! Please select 1, 2, 3 or 4.")



if __name__ == "__main__":
    main()