"""Cafe Sales Analysis
Requirements: pip install pandas matplotlib
Keep this script in the same folder as the CSV file.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv(cafe-sales.csv)

def heading(title):
    print(f"\n{'=' * 60}\n{title}\n{'=' * 60}")

heading("1. LOAD & UNDERSTAND DATA")
print("First 5 rows:\n", df.head().to_string())
print("\nLast 5 rows:\n", df.tail().to_string())
print("\nShape (rows, columns):", df.shape)
print("\nData types:\n", df.dtypes)
print("\nSummary statistics:\n", df.describe(include="all").to_string())
-
heading("2. DATA CLEANING")
print("Missing values:\n", df.isna().sum())

for col in ["item_name", "category", "city"]:
    df[col] = df[col].str.strip().str.title()
df["payment_mode"] = df["payment_mode"].str.strip()

print("\nDuplicate rows removed:", df.duplicated().sum())
df = df.drop_duplicates().reset_index(drop=True)

df["quantity"] = df["quantity"].fillna(df["quantity"].median()).round()
df["city"] = df["city"].fillna("Unknown")
df["payment_mode"] = df["payment_mode"].fillna("Unknown")

df["order_id"] = df["order_id"].astype(str)
df["order_date"] = pd.to_datetime(df["order_date"])
df["quantity"] = df["quantity"].astype(int)
df["rating"] = df["rating"].astype("Int64")

df["total_amount"] = df["quantity"] * df["unit_price"]
df["month"] = df["order_date"].dt.to_period("M")

print("\nShape after cleaning:", df.shape)
print("\nData types after cleaning:\n", df.dtypes)
print("\nMissing values after cleaning:\n", df.isna().sum())

heading("3. DATA ANALYSIS")
total_revenue = df["total_amount"].sum()
total_orders = df["order_id"].nunique()
avg_order_value = total_revenue / total_orders

top_qty = df.groupby("item_name")["quantity"].sum().sort_values(ascending=False)
top_rev = df.groupby("item_name")["total_amount"].sum().sort_values(ascending=False)
category_rev = df.groupby("category")["total_amount"].sum().sort_values(ascending=False)
city_rev = (df[df["city"] != "Unknown"].groupby("city")["total_amount"]
            .sum().sort_values(ascending=False))
monthly = df.groupby("month")["total_amount"].sum()
payments = df["payment_mode"].value_counts()
known_payments = payments.drop("Unknown", errors="ignore")
ratings = (df.groupby("item_name")["rating"].mean()
           .astype(float).sort_values(ascending=False))

print(f"Total revenue       : Rs. {total_revenue:,.0f}")
print(f"Total orders        : {total_orders}")
print(f"Average order value : Rs. {avg_order_value:,.2f}")
print("\nTop 5 items by quantity:\n", top_qty.head().to_string())
print("\nTop 5 items by revenue:\n", top_rev.head().to_string())
print("\nRevenue by category:\n", category_rev.to_string())
print("\nRevenue by city:\n", city_rev.to_string())
print("\nMonthly sales:\n", monthly.to_string())
print("\nLast order date:", df["order_date"].max().date())
print("\nPayment modes:\n", payments.to_string())
print("\nMost used payment mode:", known_payments.idxmax())
print("\nAverage rating by item:\n", ratings.round(2).to_string())
print(f"\nHighest rated: {ratings.idxmax()} ({ratings.max():.2f})")
print(f"Lowest rated : {ratings.idxmin()} ({ratings.min():.2f})")

plt.figure(figsize=(9, 5))
top_rev.head().plot(kind="bar", color="firebrick")
plt.title("Top 5 Items by Revenue")
plt.xlabel("Item")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("bar_top_items.png")

plt.figure(figsize=(10, 5))
plt.plot(monthly.index.strftime("%b %Y"), monthly.values, marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")
plt.ylim(bottom=0)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("line_monthly_sales.png")

plt.figure(figsize=(6, 6))
plt.pie(payments, labels=payments.index, autopct="%1.1f%%", startangle=90)
plt.title("Payment Modes (share of orders)")
plt.tight_layout()
plt.savefig("pie_payment_modes.png")

plt.figure(figsize=(8, 5))
plt.hist(df["rating"].dropna().astype(int), bins=[0.5, 1.5, 2.5, 3.5, 4.5, 5.5],
         edgecolor="black")
plt.title("Distribution of Customer Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("hist_ratings.png")

heading("5. INSIGHTS & SUGGESTIONS")
findings = [
    f"Total revenue is Rs. {total_revenue:,.0f} from {total_orders} orders "
    f"(average Rs. {avg_order_value:,.0f} per order).",
    f"{top_rev.index[0]} earns the most (Rs. {top_rev.iloc[0]:,.0f}), while "
    f"{top_qty.index[0]} sells the most units ({top_qty.iloc[0]}).",
    f"{category_rev.index[0]} is the top category (Rs. {category_rev.iloc[0]:,.0f}), "
    f"followed by {category_rev.index[1]} (Rs. {category_rev.iloc[1]:,.0f}). "
    f"{city_rev.index[0]} is the top city (Rs. {city_rev.iloc[0]:,.0f}).",
    f"{monthly.idxmax().strftime('%B')} had the highest sales (Rs. {monthly.max():,.0f}) "
    f"and {monthly.idxmin().strftime('%B')} the lowest (Rs. {monthly.min():,.0f}).",
    f"{known_payments.idxmax()} is the most used payment mode "
    f"({known_payments.max() / len(df):.0%} of orders). {ratings.idxmax()} is rated "
    f"highest ({ratings.max():.2f}) and {ratings.idxmin()} lowest ({ratings.min():.2f}).",
]

suggestions = [
    f"Offer combos pairing {top_rev.index[0]} with a drink such as "
    f"{ratings.idxmax()} to raise the average order value.",
    f"Check the recipe and serving quality of {ratings.idxmin()}, "
    "the lowest-rated item, and ask customers for feedback.",
    f"Run offers in slow months such as {monthly.idxmin().strftime('%B')} "
    "to even out sales.",
]

print("Key findings:")
for number, text in enumerate(findings, 1):
    print(f"{number}. {text}")

print("\nSuggestions for the cafe owner:")
for number, text in enumerate(suggestions, 1):
    print(f"{number}. {text}")

plt.show() 
