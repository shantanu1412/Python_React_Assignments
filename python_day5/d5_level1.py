from db import get_connection
from tabulate import tabulate
import mysql.connector


trades = [
    (1, "INFY", "BUY", 10, 1500, "2026-11-02"),
    (2, "TCS", "BUY", 5, 3800, "2026-11-02"),
    (3, "INFY", "SELL", 4, 1550, "2026-11-03"),
    (4, "TCS", "SELL", 2, 3900, "2026-11-04"),
    (5, "RELIANCE", "BUY", 3, 2450, "2026-11-05"),
    (6, "WIPRO", "BUY", 20, 450, "2026-11-06")
]


connection = None
cursor = None

try:
    connection = get_connection()
    cursor = connection.cursor() #A cursor is an object used to execute SQL statements and retrieve their results

    print("MySQL connected successfully!")

    # Create table
    with open("schema.sql", "r") as file:
        schema = file.read()

    cursor.execute(schema) #Executes the SQL statement in MySQL

    # Insert trades parameterized query here %s represents placeholders for values.
    insert_query = """
        INSERT INTO trades
        (trade_id, symbol, side, quantity, price, date)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    cursor.executemany(insert_query, trades) #We pass actual data and executemany - executes the same SQL statement for multiple rows of data.
    connection.commit()

    print(f"Successfully inserted {cursor.rowcount} trades.")

    # Read all trades
    cursor.execute("SELECT * FROM trades")
    rows = cursor.fetchall() #Returns all result rows as a list of tuples.

    print("\nAll Trades:")
    print(tabulate(
        rows,
        headers=["ID", "Trade ID", "Symbol", "Side",
                 "Quantity", "Price", "Date"],
        tablefmt="grid"
    ))

    # Total row count
    cursor.execute("SELECT COUNT(*) FROM trades")
    total_rows = cursor.fetchone()[0]

    # Total BUY value
    cursor.execute("""
        SELECT SUM(quantity * price)
        FROM trades
        WHERE side = 'BUY'
    """)
    buy_value = cursor.fetchone()[0] or 0

    # Total SELL value
    cursor.execute("""
        SELECT SUM(quantity * price)
        FROM trades
        WHERE side = 'SELL'
    """)
    sell_value = cursor.fetchone()[0] or 0

    print("\n========== TRADE SUMMARY ==========")
    print("Total rows:", total_rows)
    print(f"Total BUY value: {buy_value:.2f}")
    print(f"Total SELL value: {sell_value:.2f}")

except mysql.connector.Error as error:
    print("Database error:", error)

except FileNotFoundError:
    print("Error: schema.sql file not found.")

except Exception as error:
    print("Something went wrong:", error)

finally:
    if cursor:
        cursor.close()

    if connection and connection.is_connected():
        connection.close()
        print("\nMySQL connection closed.")