
import json
from trade_repo import TradeRepository


def export_holdings():
    repo = TradeRepository()

    holdings = repo.holdings()

    with open("holdings.json", "w", encoding="utf-8") as file:
        json.dump(holdings, file, indent=4, default=str)

    print("Holdings exported successfully to holdings.json")


if __name__ == "__main__":
    export_holdings()
