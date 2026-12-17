import csv
import json

total_rows = 0
buy_rows = 0
sell_rows = 0


try:
    with open("trades.csv","r",newline="")as file:
        reader = DictReader(file)

        print("Symbol  Side  Quantity  Price")

        for row in reader:
            print(
                row["symbol"],
                row["side"],
                row["quantity"],
                row["price"]
            )

            total_row +=1

            if row["side"].upper() == "BUY":
                buy_rows += 1
            elif row["side"].upper() == "SELL":
                sell_rows += 1

        print("\nTrade Summary")
        print("Total rows:", total_rows)
        print("BUY rows:", buy_rows)
        print("SELL rows:", sell_rows)


        summary = {
        "total_rows": total_rows,
        "buy_rows": buy_rows,
        "sell_rows": sell_rows
        }

    with open("level1_summary.json", "w") as file:
        json.dump(summary, file, indent=4)


    print("\nSummary saved to level1_summary.json")

except FileNot:
    print("invalid file / file not found")                