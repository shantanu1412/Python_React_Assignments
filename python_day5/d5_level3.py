
from trade_repo import TradeRepository

repo = TradeRepository()

# Test 1: Display holdings
print("\n--- Holdings ---")
holdings = repo.holdings()

for item in holdings:
    print(item)

# Test 2: Display first page (3 records)
print("\n--- Page 1 ---")
page1 = repo.list_page(page=1, page_size=3)

for trade in page1:
    print(trade)

# Test 3: Display second page
print("\n--- Page 2 ---")
page2 = repo.list_page(page=2, page_size=3)

for trade in page2:
    print(trade)
