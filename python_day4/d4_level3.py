import csv
import json
import logging
import math
import sys

logging.basicConfig(
        #filename="trade_processing.log",
        #filemode="w",
        level=logging.INFO,
        format="%(levelname)s: %(message)s",
        handlers=[
        logging.FileHandler("trade_processing.log", mode="w"),
        logging.StreamHandler() ],
    
        force=True
)

class InvalidTradeError(Exception):
    pass

def validate_trade(row):

    symbol = row.get("symbol", "").strip() #get() retrieves a value from a dictionary using its key.  
    #"symbol" is the dictionary key. and "" - is default value when key does not exist

    if not symbol:
        raise InvalidTradeError("Symbol cannot be empty")

    side = row.get("side","").strip().upper()

    if side not in ("BUY", "SELL"):
        raise InvalidTradeError("Side must be BUY or SELL")

    try:
        quantity_value = float(row.get("quantity",""))
        #raise ValueError("Quantity must be a whole number greater than 0")

    except ValueError:
        raise InvalidTradeError("Quantity must be a whole number greater than 0")

    if not math.isfinite(quantity_value) or not quantity_value.is_integer() or quantity_value <= 0:
        raise InvalidTradeError("Quantity must be a whole number greater than 0")

    quantity = int(quantity_value)


    # Check price
    try:
        price = float(row.get("price", ""))
    except ValueError:
        raise InvalidTradeError("Price must be a number greater than 0")

    if not math.isfinite(price) or price <= 0:
        raise InvalidTradeError("Price must be a number greater than 0")

    return {
        "id": row.get("trade_id", ""),
        "symbol": symbol,
        "side": side,
        "quantity": quantity,
        "price": price
    }



def main():

    if len(sys.argv) < 2:
        print("Usage: python d4_level3.py <filename.csv>")
        return


    filename = sys.argv[1]

    total_rows = 0
    valid_rows = 0
    invalid_rows = 0

    total_buy_value = 0.0
    total_sell_value = 0.0


    seen_trade_ids = set()
    per_symbol = {}

    logging.info(" trade process start")

    try:

        with open(filename,"r",newline="") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames is None:
                print("The CSV file is empty. Please provide a file with headers.")
                logging.warning("Empty CSV file: %s", filename)
                return

            required_columns = {"trade_id", "symbol", "side", "quantity", "price"}

            if not required_columns.issubset(reader.fieldnames):
                missing = required_columns - set(reader.fieldnames)

                print(f"Missing required columns: {', '.join(sorted(missing))}")
                logging.error("Missing required columns: %s", missing)
                return

            # prepare rejected rows csv

            with open("invalid_rows_file.csv","w",newline="") as invalid_file:

                fieldnames = reader.fieldnames + ["reason"]

                writer = csv.DictWriter(
                    invalid_file ,
                    fieldnames= fieldnames
                )

                writer.writeheader()

                for row in reader :
                    total_rows +=1
                    trade_id = row.get("trade_id","unknown")

                    if trade_id and trade_id in seen_trade_ids:
                        invalid_rows += 1
                        reason = "Duplicate trade ID"

                        logging.warning(
                            "Trade ID %s : %s",
                            trade_id,
                            reason
                        )

                        rejected_row = dict(row)
                        rejected_row["reason"] = reason
                        writer.writerow(rejected_row)

                        continue

                    if trade_id :
                        seen_trade_ids.add(trade_id)

                    try:
                        trade = validate_trade(row)

                        valid_rows +=1

                        symbol = trade["symbol"]
                        side = trade["side"]
                        quantity = trade["quantity"]
                        price = trade["price"]

                        trade_value = quantity*price


                        if symbol not in per_symbol:
                            per_symbol[symbol] = {
                                "trade_count": 0,
                                "total_buy_value": 0.0,
                                "total_sell_value": 0.0,
                                "total_buy_quantity": 0
                            }

                        details = per_symbol[symbol]
                        details["trade_count"] += 1


                        if side == "BUY":
                            total_buy_value += trade_value
                            details["total_buy_value"] += trade_value
                            details["total_buy_quantity"] += quantity

                        elif side == "SELL":

                            total_sell_value += trade_value
                            details["total_sell_value"] += trade_value  
                            
                    


                    except InvalidTradeError as err:  

                        invalid_rows+=1
                        reason = str(err)   

                        logging.warning(
                            "Trade ID %s: %s",
                            trade_id or "unknown",
                            reason
                        )

                        rejected_row = dict(row)
                        rejected_row["reason"] = reason
                        writer.writerow(rejected_row)


                for symbol, details in per_symbol.items():

                    buy_quantity = details.pop("total_buy_quantity")

                    if buy_quantity > 0:
                        average_buy_price = (
                            details["total_buy_value"] / buy_quantity
                        )
                    else:
                        average_buy_price = 0.0

                    details["average_buy_price"] = round(average_buy_price, 2)

                    details["total_buy_value"] = round(
                        details["total_buy_value"], 2
                    )

                    details["total_sell_value"] = round(
                        details["total_sell_value"], 2
                    )


                summary = {
                    "total_rows": total_rows,
                    "valid_rows": valid_rows,
                    "invalid_rows": invalid_rows,
                    "total_buy_value": round(total_buy_value, 2),
                    "total_sell_value": round(total_sell_value, 2),
                    "per_symbol": per_symbol
                }

                with open("summary.json","w",newline="") as summary_file:
                    json.dump(summary,summary_file,indent=4)

                print("\n========== TRADE SUMMARY ==========")
                print(f"Total rows: {total_rows}")
                print(f"Valid rows: {valid_rows}")
                print(f"Invalid rows: {invalid_rows}")
                print(f"Total BUY value: {total_buy_value:.2f}")
                print(f"Total SELL value: {total_sell_value:.2f}")

                print("\nPer-symbol details:")

                for symbol, details in per_symbol.items():
                    print(f"\nSymbol: {symbol}")
                    print(f"Trade count: {details['trade_count']}")
                    print(f"BUY value: {details['total_buy_value']:.2f}")
                    print(f"SELL value: {details['total_sell_value']:.2f}")
                    print(f"Average BUY price: {details['average_buy_price']:.2f}")

                logging.info("Total rows: %d", total_rows)
                logging.info("Valid rows: %d", valid_rows)
                logging.info("Invalid rows: %d", invalid_rows)
                logging.info("Trade processing completed")

                print("\nFiles created:")
                print("1. summary.json")
                print("2. invalid_rows.csv")
                print("3. trade_processing.log")
            



    except FileNotFoundError:
        print(f"File not found: {filename}")
        logging.error("File not found: %s", filename)


if __name__ == "__main__":
    main()        