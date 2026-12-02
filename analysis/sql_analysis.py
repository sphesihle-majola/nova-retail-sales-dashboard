
import sqlite3
import pandas as pd
from pathlib import Path

db_path = Path(__file__).resolve().parent.parent / "data" / "retail.db"

conn = sqlite3.connect(db_path)

query = """
SELECT
    SUM(Revenue) AS Total_Revenue,
    COUNT(DISTINCT Sale_ID) AS Total_Transactions,
    SUM(Quantity) AS Total_Units,
    AVG(Revenue) AS Average_Transaction,
    MAX(Revenue) AS Highest_Transaction,
    MIN(Revenue) AS Lowest_Transaction
FROM sales;
"""

result = pd.read_sql_query(query, conn)

print("BUSINESS PERFORMANCE SUMMARY - SQL")
print(result.to_string(index=False))

conn.close()
