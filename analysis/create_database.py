
import pandas as pd
import sqlite3
from pathlib import Path

# Locate the project folder
project_path = Path(__file__).resolve().parent.parent

# Locate the CSV file
csv_path = project_path / "data" / "sales_data.csv"

# Define the database location
db_path = project_path / "data" / "retail.db"

# Load the sales data
df = pd.read_csv(csv_path)

# Connect to the database
conn = sqlite3.connect(db_path)

# Store the data in a database table
df.to_sql("sales", conn, if_exists="replace", index=False)

# Close the database connection
conn.close()

print("Database created successfully!")
print("Records imported:", len(df))
