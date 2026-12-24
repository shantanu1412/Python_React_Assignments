import csv
import math
from pathlib import Path
from datetime import datetime
from db import get_connection

project_folder = Path(__file__).resolve().parent  # Locate the Day 4 CSV file


csv_candidates = [
    project_folder.parent / "python_day4" / "trades.csv",
    project_folder.parent / "python-day4" / "trades.csv"
]

csv_file = next(
    (path for path in csv_candidates if path.exists()),
    None
)


def validate_trade(row):
    """Validate one CSV trade record."""

    try:
        # Support either 'id' or 'trade_id' as CSV header
        source_id = int(row.get("trade_id") or row.get("id"))

        symbol = row["symbol"].strip().upper()
        side = row["side"].strip().upper()
        quantity = int(row["quantity"])
        price = float(row["price"])

        trade_date = (
            row.get("date") or row.get("trade_date")
        ).strip()

        if not symbol:
            raise ValueError("Symbol cannot be empty")

        if side not in ("BUY", "SELL"):
            raise ValueError("Side must be BUY or SELL")

        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")

        if not math.isfinite(price) or price <= 0:
            raise ValueError("Price must be positive and finite")

        datetime.strptime(trade_date, "%Y-%m-%d")

        return {
            "source_trade_id": source_id,
            "trade_id": source_id,
            "symbol": symbol,
            "side": side,
            "quantity": quantity,
            "price": price,
            "date": trade_date
        }

    except (ValueError, TypeError, KeyError, AttributeError) as error:
        print(f"Invalid row: {error}")
        return None



def import_trades():

    if csv_file is None:
        print("Error: Day 4 trades.csv file not found.")
        return

    valid_trades = []
    invalid_count = 0

    # Read and validate CSV records
    with open(csv_file, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            trade = validate_trade(row)

            if trade is None:
                invalid_count += 1
            else:
                valid_trades.append(trade)

    connection = None
    cursor = None

    inserted_count = 0
    duplicate_count = 0

    try:
        connection = get_connection()
        cursor = connection.cursor()

        query = """
            INSERT IGNORE INTO day4_imports
            (
                source_trade_id,
                trade_id,
                symbol,
                side,
                quantity,
                price,
                date
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        # Insert all valid records in one transaction
        for trade in valid_trades:

            values = (
                trade["source_trade_id"],
                trade["trade_id"],
                trade["symbol"],
                trade["side"],
                trade["quantity"],
                trade["price"],
                trade["date"]
            )

            cursor.execute(query, values)

            if cursor.rowcount == 1:
                inserted_count += 1
            else:
                duplicate_count += 1

        # Save all inserts together
        connection.commit()

        print("\n========== CSV IMPORT SUMMARY ==========")
        print("Inserted records:", inserted_count)
        print("Duplicate records:", duplicate_count)
        print("Invalid records:", invalid_count)

    except Exception as error:

        if connection:
            connection.rollback()

        print("Import failed. All transaction changes rolled back.")
        print("Error:", error)

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()


if __name__ == "__main__":
    import_trades()
