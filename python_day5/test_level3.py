
from db import get_connection
from trade_repo import TradeRepository


def setup_test_data():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("DELETE FROM day4_imports_test")

        query = """
            INSERT INTO day4_imports_test
            (trade_id, source_trade_id, symbol, side, quantity, price, date)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        records = [
            (1, 101, "INFY", "BUY", 10, 1500, "2026-12-01"),
            (2, 102, "INFY", "SELL", 4, 1550, "2026-12-02"),
            (3, 103, "TCS", "BUY", 5, 3800, "2026-12-03"),
            (4, 104, "TCS", "SELL", 2, 3900, "2026-12-04"),
            (5, 105, "WIPRO", "BUY", 20, 450, "2026-12-05"),
            (6, 106, "RELIANCE", "BUY", 3, 2450, "2026-12-06")
        ]

        cursor.executemany(query, records)
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def run_tests():
    setup_test_data()

    repo = TradeRepository("day4_imports_test")

    # Test 1: Holdings count
    holdings = repo.holdings()
    assert len(holdings) == 4

    # Test 2: INFY net quantity
    infy = next(item for item in holdings if item["symbol"] == "INFY")
    assert infy["net_quantity"] == 6

    # Test 3: TCS net quantity
    tcs = next(item for item in holdings if item["symbol"] == "TCS")
    assert tcs["net_quantity"] == 3

    # Test 4: WIPRO net quantity
    wipro = next(item for item in holdings if item["symbol"] == "WIPRO")
    assert wipro["net_quantity"] == 20

    # Test 5: First page contains 3 records
    page1 = repo.list_page(1, 3)
    assert len(page1) == 3

    # Test 6: Second page contains 3 records
    page2 = repo.list_page(2, 3)
    assert len(page2) == 3

    # Test 7: Invalid page should raise ValueError
    try:
        repo.list_page(0, 3)
        assert False, "Expected ValueError"
    except ValueError:
        pass

    print("All 7 Level 3 tests passed!")


if __name__ == "__main__":
    run_tests()
