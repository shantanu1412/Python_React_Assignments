from trade_repo import TradeRecord, TradeRepository
from tabulate import tabulate
from datetime import datetime


repo = TradeRepository()

def display_trades(trades):
    if not trades:
        print("No trades found.")
        return

    print(tabulate(
        trades,
        headers="keys",
        tablefmt="grid"
    ))



def add_trade():
    try:
        symbol = input("Enter symbol: ").strip().upper()
        side = input("Enter side (BUY/SELL): ").strip().upper()
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))
        trade_date = input("Enter date (YYYY-MM-DD): ").strip()

        # Check date format
        datetime.strptime(trade_date, "%Y-%m-%d")

        trade = TradeRecord(
            symbol=symbol,
            side=side,
            quantity=quantity,
            price=price,
            trade_date=trade_date
        )

        # Validate before database insertion
        trade.validate()

        new_id = repo.add(trade)

        print(f"Trade added successfully. Database ID: {new_id}")

    except ValueError as error:
        print("Invalid input:", error)

    except Exception as error:
        print("Error:", error)

def view_all():
    trades = repo.list()
    display_trades(trades)


def search_by_symbol():
    symbol = input("Enter symbol to search: ").strip().upper()

    if not symbol:
        print("Symbol cannot be empty.")
        return

    trades = repo.list(symbol=symbol)
    display_trades(trades)   


def update_trade():
    try:
        trade_id = int(input("Enter database ID: "))
        quantity = int(input("Enter new quantity: "))
        price = float(input("Enter new price: "))

        if trade_id <= 0:
            raise ValueError("ID must be greater than 0")

        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")

        if price <= 0:
            raise ValueError("Price must be greater than 0")

        updated = repo.update(trade_id, quantity, price)

        if updated:
            print("Trade updated successfully.")
        else:
            print("Trade ID not found.")

    except ValueError as error:
        print("Invalid input:", error)

    except Exception as error:
        print("Error:", error)  


def delete_trade():
    try:
        trade_id = int(input("Enter database ID to delete: "))

        if trade_id <= 0:
            raise ValueError("ID must be greater than 0")

        deleted = repo.delete(trade_id)

        if deleted:
            print("Trade deleted successfully.")
        else:
            print("Trade ID not found.")

    except ValueError as error:
        print("Invalid input:", error)

    except Exception as error:
        print("Error:", error)      

def show_summary():
    summary = repo.summary_by_symbol()
    display_trades(summary)



def main():

    while True:

        print("\n========== TRADE MANAGEMENT SYSTEM ==========")
        print("1. Add trade")
        print("2. View all")
        print("3. Search by symbol")
        print("4. Update quantity and price")
        print("5. Delete trade")
        print("6. Summary")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                add_trade()

            elif choice == "2":
                view_all()

            elif choice == "3":
                search_by_symbol()

            elif choice == "4":
                update_trade()

            elif choice == "5":
                delete_trade()

            elif choice == "6":
                show_summary()

            elif choice == "7":
                print("Thank you! Exiting application.")
                break

            else:
                print("Invalid choice. Please enter 1 to 7.")

        except Exception as error:
            print("Application error:", error)


if __name__ == "__main__":
    main()