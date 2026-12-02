
import pandas as pd
from pathlib import Path

# Locate our dataset
file_path = Path(__file__).resolve().parent.parent / "data" / "sales_data.csv"

# Load the dataset
df = pd.read_csv(file_path)

# Display the first five records
print("\nFIRST FIVE RECORDS")
print(df.head())

# Check the dataset size
print("\nDATASET SIZE")
print(df.shape)

# Check column names and data types
print("\nDATASET INFORMATION")
df.info()

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Display statistical information
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# Check for duplicate transaction IDs
print("\nDUPLICATE SALE IDs")
print(df["Sale_ID"].duplicated().sum())

# Check for invalid quantities
print("\nINVALID QUANTITIES")
print(df[df["Quantity"] <= 0])

# Check for invalid prices
print("\nINVALID PRICES")
print(df[df["Unit_Price"] <= 0])

# Validate revenue calculations
print("\nINCORRECT REVENUE")
print(df[df["Revenue"] !=
         df["Quantity"] * df["Unit_Price"]])

# Convert Date into a datetime format
df["Date"] = pd.to_datetime(df["Date"])

print("\nUPDATED DATA TYPES")
print(df.dtypes)
