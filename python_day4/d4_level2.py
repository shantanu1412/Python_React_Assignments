#what 
import csv
import json
import logging
import math


# Configure logging
logging.basicConfig(
    filename="trade_processing.log",
    filemode="w",
    level=logging.INFO,
    format="%(levelname)s: %(message)s",
    force=True
)


def validate_trade(row):

    symbol = row.get("symbol", "").strip() #get() retrieves a value from a dictionary using its key.  
    #"symbol" is the dictionary key. and "" - is default value when key does not exist

    if not symbol:
        raise ValueError("Symbol cannot be empty")

    side = row.get("side","").strip()

    if side not in ("BUY", "SELL"):
        raise ValueError("Side must be BUY or SELL")

    try:
        quantity_value = float(row.get("quantity",""))
        #raise ValueError("Quantity must be a whole number greater than 0")

    except ValueError:
        raise ValueError("Quantity must be a whole number greater than 0")

    if not math.isfinite(quantity_value) or not quantity_value.is_integer() or quantity_value <= 0:
        raise ValueError("Quantity must be a whole number greater than 0")

    quantity = int(quantity_value)


    # Check price
    try:
        price = float(row.get("price", ""))
    except ValueError:
        raise ValueError("Price must be a number greater than 0")

    if not math.isfinite(price) or price <= 0:
        raise ValueError("Price must be a number greater than 0")

    return {
        "id": row.get("id", ""),
        "symbol": symbol,
        "side": side,
        "quantity": quantity,
        "price": price
    }


def main():

    total_rows = 0
    valid_rows = 0
    invalid_rows = 0

    total_buy_value = 0.0
    total_sell_value = 0.0

    net_quantity_by_symbol = {}  # key - symbol and value - quantity

    logging.info("trade processing ")

    try:

        with open("trades.csv","r",newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:

                total_rows += 1

                trade_id = row.get("id", "unknown") # This line retrieves the trade ID from the current CSV row and stores it in the variable trade_id

                try:
                    trade = validate_trade(row) # trade is dictionary contain on by one values of csv file ( trade = {})
                    valid_rows += 1

                    symbol = trade["symbol"]
                    side = trade["side"]
                    quantity = trade["quantity"]
                    price = trade["price"]

                    trade_value = quantity*price


                    if side == "BUY":
                        total_buy_value += trade_value
                        net_quantity_by_symbol[symbol] = (
                            net_quantity_by_symbol.get(symbol, 0) + quantity
                        )

                    elif side == "SELL":
                        total_sell_value += trade_value
                        net_quantity_by_symbol[symbol] = (
                            net_quantity_by_symbol.get(symbol, 0) - quantity
     
                        )
    
                except ValueError as error:
                    invalid_rows += 1

                    # logging warning - Used when a trade contains invalid data.

                    logging.warning(
                        "Trade ID %s: %s",
                        trade_id,
                        error)

    # Create summary dictionary
        summary = {
            "total_rows": total_rows,
            "valid_rows": valid_rows,
            "invalid_rows": invalid_rows,
            "total_buy_value": round(total_buy_value, 2),
            "total_sell_value": round(total_sell_value, 2),
            "net_quantity_by_symbol": net_quantity_by_symbol
          }

        with open("summary.json","w",newline="" )as file:
            json.dump(summary,file,indent=4)


        # Print summary
        print("\n========== TRADE SUMMARY ==========")
        print(f"Total rows: {total_rows}")
        print(f"Valid rows: {valid_rows}")
        print(f"Invalid rows: {invalid_rows}")
        print(f"Total BUY value: {total_buy_value:.2f}")
        print(f"Total SELL value: {total_sell_value:.2f}")

        print("\nNet quantity by symbol:")   

        for symbol, quantity in net_quantity_by_symbol.items():
                
                print(f"{symbol}: {quantity}")

                #loggng info -  Used to record normal information.

                logging.info("Total rows: %d", total_rows)
                logging.info("Valid rows: %d", valid_rows)
                logging.info("Invalid rows: %d", invalid_rows)
                logging.info("Total BUY value: %.2f", total_buy_value)
                logging.info("Total SELL value: %.2f", total_sell_value)
                logging.info("Trade processing completed")

                print("\nSummary saved to summary.json")
                print("Log saved to trade_processing.log")
 
    except FileNotFoundError:
        print("trades.csv not found. Check the file name.")

        # error logging - Used when the CSV file is missing.
        logging.error("trades.csv not found") 
                


if __name__ =="__main__":
    main()



    

