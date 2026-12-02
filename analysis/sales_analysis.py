
import pandas as pd
from pathlib import Path

# Load our dataset
file_path = Path(__file__).resolve().parent.parent / "data" / "sales_data.csv"

df = pd.read_csv(file_path)

# Calculate business KPIs
total_revenue = df["Revenue"].sum()

total_transactions = df["Sale_ID"].nunique()

total_units = df["Quantity"].sum()

average_transaction = total_revenue / total_transactions

# Display KPIs
print("\nBUSINESS PERFORMANCE SUMMARY")

print(f"Total Revenue: R{total_revenue:,.2f}")
print(f"Total Transactions: {total_transactions}")
print(f"Total Units Sold: {total_units}")
print(f"Average Transaction Value: R{average_transaction:,.2f}")

# Calculate revenue by branch
branch_revenue = df.groupby("Branch")["Revenue"].sum()

# Rank branches from highest to lowest
branch_revenue = branch_revenue.sort_values(ascending=False)

print("\nREVENUE BY BRANCH")
print(branch_revenue)

# Analyse revenue by product
product_revenue = df.groupby("Product")["Revenue"].sum()

product_revenue = product_revenue.sort_values(
    ascending=False
)

print("\nREVENUE BY PRODUCT")
print(product_revenue)

# Analyse units sold by product
product_quantity = df.groupby("Product")["Quantity"].sum()

product_quantity = product_quantity.sort_values(
    ascending=False
)

print("\nUNITS SOLD BY PRODUCT")
print(product_quantity)

# Analyse revenue by category
category_revenue = df.groupby("Category")["Revenue"].sum()

print("\nREVENUE BY CATEGORY")
print(category_revenue)

# Convert dates
df["Date"] = pd.to_datetime(df["Date"])

# Extract the year and month
df["Month"] = df["Date"].dt.to_period("M")

# Calculate monthly revenue
monthly_revenue = df.groupby("Month")["Revenue"].sum()

print("\nMONTHLY REVENUE")
print(monthly_revenue)
