
import pandas as pd
import numpy as np
from pathlib import Path

# Make our results reproducible
np.random.seed(42)

# Number of sales records
num_sales = 1000

# Business information
branches = ["Durban", "Empangeni", "Richards Bay"]

products = {
    "Laptop": ("Electronics", 8000),
    "Mouse": ("Electronics", 250),
    "Keyboard": ("Electronics", 450),
    "Monitor": ("Electronics", 2500),
    "Kettle": ("Home Appliances", 350),
    "Microwave": ("Home Appliances", 1800),
    "Toaster": ("Home Appliances", 400),
    "Blender": ("Home Appliances", 650)
}

records = []

# Generate sales transactions
for i in range(num_sales):

    product = np.random.choice(list(products.keys()))
    category, price = products[product]

    quantity = np.random.randint(1, 6)

    date = pd.Timestamp("2025-01-01") + pd.Timedelta(
        days=int(np.random.randint(0, 365))
    )

    records.append({
        "Sale_ID": i + 1,
        "Date": date,
        "Branch": np.random.choice(branches),
        "Category": category,
        "Product": product,
        "Quantity": quantity,
        "Unit_Price": price,
        "Revenue": quantity * price
    })

# Convert records into a DataFrame
df = pd.DataFrame(records)

# Save the dataset
output_path = Path(__file__).resolve().parent.parent / "data" / "sales_data.csv"

df.to_csv(output_path, index=False)

# Display results
print(df.head())
print("Total records:", len(df))
print("Dataset created successfully!")
