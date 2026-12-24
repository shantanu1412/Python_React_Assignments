
from dataclasses import dataclass
from db import get_connection


@dataclass
class TradeRecord:

    

    symbol: str
    side: str
    quantity: int
    price: float
    trade_date: str
    trade_id: int = None

    def validate(self):
        if self.side not in ("BUY", "SELL"):
            raise ValueError("Side must be BUY or SELL")

        if self.quantity <= 0:
            raise ValueError("Quantity must be greater than 0")

        if self.price <= 0:
            raise ValueError("Price must be greater than 0")


class TradeRepository:

    def __init__(self, table_name="day4_imports"):
            allowed_tables = ("day4_imports", "day4_imports_test")
    
            if table_name not in allowed_tables:
                raise ValueError("Invalid table name")
    
            self.table_name = table_name

    def add(self, trade):
        trade.validate()

        connection = None
        cursor = None

        try:
            connection = get_connection()
            cursor = connection.cursor()

            query = """
                INSERT INTO trades
                (trade_id, symbol, side, quantity, price, date)
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            values = (
                trade.trade_id,
                trade.symbol,
                trade.side,
                trade.quantity,
                trade.price,
                trade.trade_date
            )

            cursor.execute(query, values)
            connection.commit()

            return cursor.lastrowid

        except Exception:
            if connection:
                connection.rollback()
            raise

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def get(self, trade_id):
        connection = None
        cursor = None

        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)

            query = "SELECT * FROM trades WHERE id = %s"
            cursor.execute(query, (trade_id,))

            result = cursor.fetchone()
            return result

        except Exception:
            if connection:
                connection.rollback()
            raise

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def list(self, symbol=None, side=None):
        connection = None
        cursor = None

        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)

            query = "SELECT * FROM trades WHERE 1=1"
            values = []

            if symbol:
                query += " AND symbol = %s"
                values.append(symbol)

            if side:
                query += " AND side = %s"
                values.append(side)

            query += " ORDER BY id"

            cursor.execute(query, tuple(values))
            results = cursor.fetchall()

            return results

        except Exception:
            if connection:
                connection.rollback()
            raise

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def update(self, trade_id, quantity, price):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")

        if price <= 0:
            raise ValueError("Price must be greater than 0")

        connection = None
        cursor = None

        try:
            connection = get_connection()
            cursor = connection.cursor()

            query = """
                UPDATE trades
                SET quantity = %s, price = %s
                WHERE id = %s
            """

            cursor.execute(query, (quantity, price, trade_id))
            connection.commit()

            return cursor.rowcount > 0

        except Exception:
            if connection:
                connection.rollback()
            raise

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def delete(self, trade_id):
        connection = None
        cursor = None

        try:
            connection = get_connection()
            cursor = connection.cursor()

            query = "DELETE FROM trades WHERE id = %s"

            cursor.execute(query, (trade_id,))
            connection.commit()

            return cursor.rowcount > 0

        except Exception:
            if connection:
                connection.rollback()
            raise

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()


                

    def summary_by_symbol(self):
        connection = None
        cursor = None

        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    symbol,
                    COUNT(*) AS trade_count,
                    COALESCE(
                        SUM(CASE WHEN side = 'BUY'
                            THEN quantity * price ELSE 0 END), 0
                    ) AS total_buy_value,
                    COALESCE(
                        SUM(CASE WHEN side = 'SELL'
                            THEN quantity * price ELSE 0 END), 0
                    ) AS total_sell_value
                FROM trades
                GROUP BY symbol
                ORDER BY symbol
            """

            cursor.execute(query)
            results = cursor.fetchall()

            return results

        except Exception:
            if connection:
                connection.rollback()
            raise

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()


    
    def holdings(self):
        connection = None
        cursor = None

        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)

            query = f"""
                SELECT
                    symbol,
                    SUM(
                        CASE
                            WHEN side = 'BUY' THEN quantity
                            ELSE -quantity
                        END
                    ) AS net_quantity,

                    AVG(
                        CASE
                            WHEN side = 'BUY' THEN price
                            ELSE NULL
                        END
                    ) AS average_buy_price

                FROM {self.table_name}
                GROUP BY symbol
                HAVING net_quantity <> 0
                ORDER BY symbol
            """

            cursor.execute(query)
            results = cursor.fetchall()

            return results

        except Exception:
            if connection:
                connection.rollback()
            raise

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def list_page(self, page, page_size):
        if page < 1 or page_size < 1:
            raise ValueError("Page and page size must be positive")

        connection = None
        cursor = None

        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)

            offset = (page - 1) * page_size

            query = f"""
                SELECT *
                FROM {self.table_name}
                ORDER BY trade_id
                LIMIT %s OFFSET %s
            """

            cursor.execute(query, (page_size, offset))
            results = cursor.fetchall()

            return results

        except Exception:
            if connection:
                connection.rollback()
            raise

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()
