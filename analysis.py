import pandas as pd
from pathlib import Path

DATA = Path("data/transactions_clean.csv")
df = pd.read_csv(DATA, parse_dates=["transaction_date"])
df["revenue"] = df["transaction_qty"] * df["unit_price"]

total_revenue = df["revenue"].sum()
total_units = df["transaction_qty"].sum()

product = (df.groupby(["product_id", "product_category", "product_type", "product_detail"])
           .agg(units_sold=("transaction_qty", "sum"),
                revenue=("revenue", "sum"),
                transactions=("transaction_id", "nunique"))
           .reset_index())
product["revenue_share_pct"] = product["revenue"] / total_revenue * 100
product["volume_rank"] = product["units_sold"].rank(method="min", ascending=False).astype(int)
product["revenue_rank"] = product["revenue"].rank(method="min", ascending=False).astype(int)
product.sort_values("revenue", ascending=False).to_csv("data/product_performance.csv", index=False)

category = (df.groupby("product_category")
            .agg(units_sold=("transaction_qty", "sum"),
                 revenue=("revenue", "sum"))
            .reset_index())
category["revenue_share_pct"] = category["revenue"] / total_revenue * 100
category.sort_values("revenue", ascending=False).to_csv("data/category_performance.csv", index=False)

print(f"Transactions: {df.transaction_id.nunique():,}")
print(f"Units sold: {total_units:,}")
print(f"Revenue: ${total_revenue:,.2f}")
print("\nCategory performance:")
print(category.sort_values("revenue", ascending=False).to_string(index=False))
