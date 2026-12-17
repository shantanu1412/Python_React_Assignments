from bankutils.interest import simple_interest,compound_interest
from bankutils.trede import brokerage, net_pnl,avg_of





# Test 1: Simple interest
assert round(simple_interest(100000, 8, 3), 2) == 24000.00

# Test 2: Compound interest
assert round(compound_interest(100000, 8, 3), 2) == 25971.20

# Test 3: Brokerage minimum charge
assert brokerage(10000) == 20

# Test 4: Brokerage when calculated fee is above minimum
assert brokerage(50000) == 50

# Test 5: Gross P&L
gross, fee, net = net_pnl(100, 110, 100)
assert gross == 1000

# Test 6: Total brokerage
assert fee == 40

# Test 7: Net P&L
assert net == 960

# Test 8: Average price
assert avg_of(100, 200, 300) == 200


print("All 8 tests passed successfully!")


