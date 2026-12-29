import pandas as pd
import numpy as np


#load trades
def load_trades():
    df = pd.read_csv("trades.csv")
    return df

# 2. Clean trades

def clean_trades(df):

    df["quantity"] = pd.to_numeric(
        df["quantity"], errors="coerce"
    )

    df["price"] = pd.to_numeric(
        df["price"], errors="coerce"
    )

    df["side"] = (
        df["side"].astype("string").str.strip().str.upper()
    )

    df["symbol"] = df["symbol"].astype("string").str.strip()

    valid = df[
        df["symbol"].notna()
        & df["symbol"].ne("")
        & df["side"].isin(["BUY", "SELL"])
        & (df["quantity"] > 0)
        & (df["price"] > 0)
    ].copy()

    valid["quantity"] = valid["quantity"].astype(int)

    return valid

# 3. Build holdings

def build_holdings(valid):
    valid["trade_value"] = (valid["quantity"]*valid["price"])

      # Calculate signed quantity
    valid["signed_qty"] = np.where(
        valid["side"] == "BUY",
        valid["quantity"],
        -valid["quantity"]
    )
    buys = valid[valid["side"] == "BUY"]

    buy_summary = buys.groupby("symbol").agg(  #groupny - groups records by stock symbol and .agg() performs calculations on each group.
        buy_qty=("quantity", "sum"),  #calculates total purchased quantity
        buy_value=("trade_value", "sum")  #calculates total purchased value
    )

    # Calculate net quantity
    net = valid.groupby("symbol")["signed_qty"].sum()  #This calculates BUY quantity minus SELL quantity for every symbol.

     # Combine BUY summary and net quantity
    holdings = buy_summary.join(
        net.rename("net_qty")
    ).reset_index()

    # Calculate average BUY price
    holdings["avg_buy_price"] = (
        holdings["buy_value"] / holdings["buy_qty"]
    )

    # Hide symbols with zero net quantity
    holdings = holdings[
        holdings["net_qty"] != 0
    ].copy()

    # Calculate cost value
    holdings["cost_value"] = (
        holdings["net_qty"] * holdings["avg_buy_price"]
    )

    return holdings

# 4. Add current prices and P&L

def add_prices(holdings):

    prices = pd.read_csv("prices.csv")

    # Merge holdings with current prices
    holdings = holdings.merge(
        prices,
        on="symbol",
        how="left"
    )

    # Calculate market value
    holdings["market_value"] = (
        holdings["net_qty"] * holdings["current_price"]
    )

    # Calculate unrealised profit or loss
    holdings["unrealised_pnl"] = (
        holdings["market_value"] - holdings["cost_value"]
    )

    # Calculate P&L percentage
    holdings["pnl_pct"] = (
        holdings["unrealised_pnl"]
        / holdings["cost_value"]
    ) * 100

    # Sort by market value, highest first
    holdings = holdings.sort_values(
        "market_value",
        ascending=False,
        na_position="last"
    )

    return holdings


# 5. Main function

def main():

    # Load data
    df = load_trades()

    print("Raw trades shape:", df.shape)

    # Clean data
    valid = clean_trades(df)

    print("Valid trades:", len(valid))
    print("Invalid trades removed:", len(df) - len(valid))

    # Build holdings
    holdings = build_holdings(valid)

    # Add prices and calculate P&L
    holdings = add_prices(holdings)

    print("\n----- HOLDINGS AND P&L REPORT -----")

    # Display with 2 decimal places
    with pd.option_context("display.float_format", "{:,.2f}".format):
        print(holdings.to_string(index=False))

    # Print totals
    total_cost = holdings["cost_value"].sum()
    total_market = holdings["market_value"].sum()
    total_pnl = holdings["unrealised_pnl"].sum()

    print("\n----- PORTFOLIO TOTALS -----")

    print(f"Total Cost Value: ₹{total_cost:,.2f}")
    print(f"Total Market Value: ₹{total_market:,.2f}")
    print(f"Total Unrealised P&L: ₹{total_pnl:,.2f}")

    if holdings["current_price"].isna().any():
        print("\nWarning: Some stock prices are missing.")

    # Export CSV
    holdings.round(2).to_csv(
        "holdings.csv",
        index=False
    )

    # Export JSON
    holdings.round(2).to_json(
        "holdings.json",
        orient="records",
        indent=4
    )

    print("\nHoldings exported to holdings.csv and holdings.json")


if __name__ == "__main__":
    main()
