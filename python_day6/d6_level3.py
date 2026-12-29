import pandas as pd
import numpy as np
import logging

# Configure logging
logging.basicConfig(
    filename="d6_level3.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def load_trades():
    return pd.read_csv("trades.csv")



def clean_trades(df):
    df = df.copy()

    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["side"] = df["side"].astype("string").str.strip().str.upper()
    df["symbol"] = df["symbol"].astype("string").str.strip()

    valid = df[
        df["symbol"].notna()
        & df["symbol"].ne("")
        & df["side"].isin(["BUY", "SELL"])
        & (df["quantity"] > 0)
        & (df["price"] > 0)
    ].copy()

    valid["quantity"] = valid["quantity"].astype(int)

    removed = len(df) - len(valid)
    logging.info("Trade rows cleaned: %d valid, %d removed", len(valid), removed)

    return valid




def calculate_realised_pnl(trades):
    trades = trades.copy()
    trades["trade_value"] = trades["quantity"] * trades["price"]

    buys = trades[trades["side"] == "BUY"]
    sells = trades[trades["side"] == "SELL"]

    buy_summary = buys.groupby("symbol").agg(
        buy_qty=("quantity", "sum"),
        buy_value=("trade_value", "sum")
    )

    buy_summary["avg_buy_price"] = (
        buy_summary["buy_value"] / buy_summary["buy_qty"]
    )

    sell_summary = sells.groupby("symbol").agg(
        sell_qty=("quantity", "sum"),
        sell_value=("trade_value", "sum")
    )

    result = sell_summary.join(
        buy_summary["avg_buy_price"], how="left"
    )

    result["realised_pnl"] = (
        result["sell_value"]
        - result["sell_qty"] * result["avg_buy_price"]
    )

    return result.reset_index()


def calculate_unrealised_pnl(trades):
    trades = trades.copy()
    trades["trade_value"] = trades["quantity"] * trades["price"]

    trades["signed_qty"] = np.where(
        trades["side"] == "BUY",
        trades["quantity"],
        -trades["quantity"]
    )

    buys = trades[trades["side"] == "BUY"]

    buy_summary = buys.groupby("symbol").agg(
        buy_qty=("quantity", "sum"),
        buy_value=("trade_value", "sum")
    )

    net_qty = trades.groupby("symbol")["signed_qty"].sum()

    holdings = buy_summary.join(net_qty.rename("net_qty"))
    holdings["avg_buy_price"] = (
        holdings["buy_value"] / holdings["buy_qty"]
    )

    holdings = holdings[holdings["net_qty"] != 0].copy()

    prices = pd.read_csv("prices.csv")
    holdings = holdings.reset_index().merge(
        prices, on="symbol", how="left"
    )

    holdings["cost_value"] = (
        holdings["net_qty"] * holdings["avg_buy_price"]
    )
    holdings["market_value"] = (
        holdings["net_qty"] * holdings["current_price"]
    )
    holdings["unrealised_pnl"] = (
        holdings["market_value"] - holdings["cost_value"]
    )

    return holdings


def analyse_returns():
    history = pd.read_csv("prices_history.csv")

    history["date"] = pd.to_datetime(history["date"])
    history = history.sort_values("date").reset_index(drop=True)

    history["daily_return_pct"] = (
        history["close"].pct_change() * 100
    )

    daily_returns = history["daily_return_pct"].dropna()

    average_return = daily_returns.mean()
    volatility = daily_returns.std()

    total_return = (
        (history["close"].iloc[-1] / history["close"].iloc[0]) - 1
    ) * 100

    best_index = daily_returns.idxmax()
    worst_index = daily_returns.idxmin()

    best_day = history.loc[best_index]
    worst_day = history.loc[worst_index]

    return (
        history,
        average_return,
        volatility,
        total_return,
        best_day,
        worst_day
    )


def create_prices_json():
    prices = pd.read_csv("prices.csv")

    prices[["symbol", "current_price"]].to_json(
        "prices.json",
        orient="records",
        indent=4
    )


def main():
    report = []

    trades = load_trades()
    valid_trades = clean_trades(trades)

    report.append("FULL TRADING ANALYSIS REPORT")
    report.append("=" * 40)
    report.append(f"Total trade rows: {len(trades)}")
    report.append(f"Valid trade rows: {len(valid_trades)}")
    report.append(f"Invalid rows removed: {len(trades) - len(valid_trades)}")

    # Realised P&L
    realised = calculate_realised_pnl(valid_trades)

    report.append("\nREALISED P&L")
    report.append("-" * 40)

    for _, row in realised.iterrows():
        report.append(
            f"{row['symbol']}: Rs. {row['realised_pnl']:.2f}"
        )

    total_realised = realised["realised_pnl"].sum()
    report.append(f"Total realised P&L: Rs. {total_realised:.2f}")

    # Unrealised P&L
    holdings = calculate_unrealised_pnl(valid_trades)

    total_unrealised = holdings["unrealised_pnl"].sum()
    total_pnl = total_realised + total_unrealised

    report.append("\nUNREALISED P&L")
    report.append("-" * 40)
    report.append(f"Total unrealised P&L: Rs. {total_unrealised:.2f}")
    report.append(f"TOTAL P&L: Rs. {total_pnl:.2f}")

    if holdings["current_price"].isna().any():
        report.append("Warning: Some current stock prices are missing.")

    # Returns analysis
    (
        history,
        average_return,
        volatility,
        total_return,
        best_day,
        worst_day
    ) = analyse_returns()

    report.append("\nRETURNS ANALYSIS")
    report.append("-" * 40)

    for _, row in history.dropna(subset=["daily_return_pct"]).iterrows():
        report.append(
            f"{row['date'].date()}: {row['daily_return_pct']:.2f}%"
        )

    report.append(f"Average daily return: {average_return:.2f}%")
    report.append(f"Volatility: {volatility:.2f}%")
    report.append(f"Total return: {total_return:.2f}%")
    report.append(
        f"Best day: {best_day['date'].date()} "
        f"({best_day['daily_return_pct']:.2f}%)"
    )
    report.append(
        f"Worst day: {worst_day['date'].date()} "
        f"({worst_day['daily_return_pct']:.2f}%)"
    )

    # Create prices.json
    create_prices_json()

    # Save report
    report_text = "\n".join(report)

    print(report_text)

    with open("report.txt", "w", encoding="utf-8") as file:
        file.write(report_text)

    print("\nReport saved to report.txt")
    print("Prices exported to prices.json")


if __name__ == "__main__":
    main()
