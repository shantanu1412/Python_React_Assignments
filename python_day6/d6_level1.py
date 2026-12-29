import pandas as pd

df = pd.read_csv("trades.csv")

print("----- RAW DATA -----")
# Display shape
print("Shape:", df.shape)

print("\nFirst 5 rows:")
print(df.head())

print("\nData Information:")
df.info()

print("\n----- DATA CLEANING -----")

# Convert quantity and price into numeric values
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
df["price"] = pd.to_numeric(df["price"], errors="coerce")

# Remove extra spaces and convert side to uppercase
df["side"] = df["side"].astype("string").str.strip().str.upper()

# Remember original row count
original_count = len(df)

# Keep only valid rows
valid = df[
    df["symbol"].notna()
    & df["side"].isin(["BUY", "SELL"])
    & (df["quantity"] > 0)
    & (df["price"] > 0)
].copy()

# Convert quantity to integer
valid["quantity"] = valid["quantity"].astype(int)

# Calculate removed rows
removed_count = original_count - len(valid)

print("Rows removed:", removed_count)
print("Rows remaining:", len(valid))

# 3. Add trade_value column
valid["trade_value"] = valid["quantity"] * valid["price"]

print("\n----- CLEANED DATA -----")
print(valid)


# 4. BUY and SELL analysis
buys = valid[valid["side"] == "BUY"]
sells = valid[valid["side"] == "SELL"]

print("\n----- TRADE SUMMARY -----")

print("BUY trades:", len(buys))
print("SELL trades:", len(sells))

print("Total BUY value:", buys["trade_value"].sum())
print("Total SELL value:", sells["trade_value"].sum())

# 5. Three highest value trades
print("\n----- TOP 3 HIGHEST VALUE TRADES -----")

top_trades = valid.sort_values(
    "trade_value",
    ascending=False
).head(3)

print(top_trades)


# 6. Save cleaned data

valid.to_csv("clean_trades.csv", index=False)

print("\nCleaned data saved to clean_trades.csv")

