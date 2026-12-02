
from flask import Flask, render_template, jsonify, request
import sqlite3
from pathlib import Path

app = Flask(__name__)

db_path = Path(__file__).resolve().parent.parent / "data" / "retail.db"


@app.route("/")
def dashboard():

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row

    query = """
    SELECT
        SUM(Revenue) AS total_revenue,
        COUNT(DISTINCT Sale_ID) AS total_transactions,
        SUM(Quantity) AS total_units,
        AVG(Revenue) AS average_transaction
    FROM sales;
    """

    kpis = conn.execute(query).fetchone()
    conn.close()

    return render_template("index.html", kpis=kpis)


@app.route("/api/charts")
def chart_data():

    # Receive selected filters
    branch = request.args.get("branch", "All")
    category = request.args.get("category", "All")

    valid_branches = [
        "All", "Durban", "Empangeni", "Richards Bay"
    ]

    valid_categories = [
        "All", "Electronics", "Home Appliances"
    ]

    if branch not in valid_branches:
        return jsonify({"error": "Invalid branch"}), 400

    if category not in valid_categories:
        return jsonify({"error": "Invalid category"}), 400

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row

    # Prepare dynamic SQL conditions
    conditions = []
    params = []

    if branch != "All":
        conditions.append("Branch = ?")
        params.append(branch)

    if category != "All":
        conditions.append("Category = ?")
        params.append(category)

    where_clause = ""

    if conditions:
        where_clause = "WHERE " + " AND ".join(conditions)

    # Filtered KPI cards
    kpis = conn.execute(f"""
        SELECT
            COALESCE(SUM(Revenue), 0) AS total_revenue,
            COUNT(DISTINCT Sale_ID) AS total_transactions,
            COALESCE(SUM(Quantity), 0) AS total_units,
            COALESCE(AVG(Revenue), 0) AS average_transaction
        FROM sales
        {where_clause}
    """, params).fetchone()

    # Monthly revenue
    monthly = conn.execute(f"""
        SELECT strftime('%Y-%m', Date) AS month,
               SUM(Revenue) AS revenue
        FROM sales
        {where_clause}
        GROUP BY month
        ORDER BY month
    """, params).fetchall()

    # Branch performance
    branches = conn.execute(f"""
        SELECT Branch AS branch,
               SUM(Revenue) AS revenue
        FROM sales
        {where_clause}
        GROUP BY Branch
        ORDER BY revenue DESC
    """, params).fetchall()

    # Category performance
    categories = conn.execute(f"""
        SELECT Category AS category,
               SUM(Revenue) AS revenue
        FROM sales
        {where_clause}
        GROUP BY Category
    """, params).fetchall()

    # Product performance by revenue
    product_revenue = conn.execute(f"""
        SELECT Product AS product,
               SUM(Revenue) AS revenue
        FROM sales
        {where_clause}
        GROUP BY Product
        ORDER BY revenue DESC
    """, params).fetchall()

    # Product performance by units sold
    product_units = conn.execute(f"""
        SELECT Product AS product,
               SUM(Quantity) AS units
        FROM sales
        {where_clause}
        GROUP BY Product
        ORDER BY units DESC
    """, params).fetchall()

    conn.close()




    # Generate automated business insights
    total_revenue = kpis["total_revenue"]

    insights = {}

    if branches and total_revenue > 0:
        top_branch = branches[0]

        insights["top_branch"] = {
            "name": top_branch["branch"],
            "revenue": top_branch["revenue"],
            "percentage": round(
                top_branch["revenue"] / total_revenue * 100, 2
            )
        }

    if monthly:
        best_month = max(
            monthly, key=lambda row: row["revenue"]
        )

        worst_month = min(
            monthly, key=lambda row: row["revenue"]
        )

        insights["best_month"] = dict(best_month)
        insights["worst_month"] = dict(worst_month)

    if product_revenue and total_revenue > 0:
        top_product = product_revenue[0]

        insights["top_product"] = {
            "name": top_product["product"],
            "revenue": top_product["revenue"],
            "percentage": round(
                top_product["revenue"] / total_revenue * 100, 2
            )
        }

    if product_units:
        insights["most_sold_product"] = dict(product_units[0])

    
    return jsonify({
        "kpis": dict(kpis),
        "monthly": [dict(row) for row in monthly],
        "branches": [dict(row) for row in branches],
        "categories": [dict(row) for row in categories],
        "product_revenue": [dict(row) for row in product_revenue],
        "product_units": [dict(row) for row in product_units],
        "insights": insights
    })


if __name__ == "__main__":
    app.run(debug=True)
