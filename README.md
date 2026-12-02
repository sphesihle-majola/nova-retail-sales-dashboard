
# Nova Retail | Business Intelligence Dashboard

## Project Overview

Nova Retail is an interactive, full-stack business intelligence
dashboard designed to analyse retail sales performance and
support data-driven business decision-making.

The application analyses 1,000 synthetic sales transactions
across three retail branches in KwaZulu-Natal, South Africa:

- Durban
- Empangeni
- Richards Bay

The project combines data analysis, database management,
backend development, frontend development and business
intelligence into a single application.

## Dashboard Preview

### Sales Overview

![Sales Overview](screenshots/dashboard-overview.png)

### Performance Analysis

![Performance Analysis](screenshots/performance-analysis.png)

### Automated Business Insights

![Business Insights](screenshots/business-insights.png)

### Interactive Filtering

![Interactive Filtering](screenshots/interactive-filtering.png)

## Business Problem

Retail businesses require accessible and reliable information
to monitor sales performance, identify revenue trends,
evaluate product performance and support management decisions.

Analysing individual sales records manually can be
time-consuming and inefficient.

Nova Retail addresses this problem by transforming raw sales
data into interactive visualisations, performance indicators
and automated business insights.

## Project Objectives

- Generate and analyse retail sales data.
- Validate data quality and consistency.
- Store and retrieve sales records using SQL.
- Monitor key business performance indicators.
- Compare revenue across branches and product categories.
- Identify leading products and monthly revenue trends.
- Provide interactive filtering capabilities.
- Generate rule-based business recommendations.

## Key Features

### Performance Indicators

- Total revenue
- Total transactions
- Total units sold
- Average transaction value

### Interactive Visualisations

- Monthly revenue trends
- Branch revenue performance
- Category revenue distribution
- Product revenue rankings
- Product units sold rankings

### Dynamic Filtering

Users can filter the dashboard by branch and product category.

Performance indicators, charts and business insights update
according to the selected filters.

### Automated Business Insights

The application identifies:

- Leading revenue branch
- Highest revenue month
- Lowest revenue month
- Leading revenue product
- Product with the highest sales quantity

The dashboard also provides rule-based management
recommendations based on selected sales data.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and backend development |
| Pandas | Data manipulation and analysis |
| NumPy | Synthetic data generation |
| SQLite | Database management |
| SQL | Data retrieval and aggregation |
| Flask | Web application and API development |
| HTML | User interface structure |
| CSS | Styling and responsive design |
| JavaScript | Dynamic dashboard functionality |
| Chart.js | Interactive data visualisation |
| VS Code | Development environment |

## System Architecture

The application follows a three-layer architecture:

1. Presentation Layer
   HTML, CSS, JavaScript and Chart.js.

2. Application Layer
   Python, Flask, API endpoints and business logic.

3. Data Layer
   SQLite database and SQL queries.

## Project Structure

    retails-sales-dashboard/
    |
    |-- analysis/
    |   |-- generate_data.py
    |   |-- explore_data.py
    |   |-- sales_analysis.py
    |   |-- create_database.py
    |   |-- sql_analysis.py
    |
    |-- dashboard/
    |   |-- app.py
    |   |-- static/
    |   |   |-- style.css
    |   |   |-- script.js
    |   |-- templates/
    |       |-- index.html
    |
    |-- data/
    |   |-- sales_data.csv
    |   |-- retail.db
    |
    |-- requirements.txt
    |-- README.md

## Key Findings

The synthetic 2025 sales dataset produced the following results:

| Performance Indicator | Result |
|---|---:|
| Total Revenue | R5,767,850.00 |
| Total Transactions | 1,000 |
| Total Units Sold | 2,964 |
| Average Transaction Value | R5,767.85 |
| Leading Branch | Durban |
| Leading Revenue Product | Laptop |
| Most Units Sold | Monitor |
| Highest Revenue Month | June 2025 |
| Lowest Revenue Month | September 2025 |

Laptop sales contributed approximately 57.70% of total revenue,
while Monitor recorded the highest sales quantity of 440 units.

## Installation and Setup

Ensure Python is installed on your computer.

Open a terminal in the project directory.

Install the required dependencies:

    python -m pip install -r requirements.txt

Generate the synthetic dataset:

    python analysis/generate_data.py

Create the SQLite database:

    python analysis/create_database.py

Start the Flask application:

    python dashboard/app.py

Open the following address in your browser:

    http://127.0.0.1:5000/

The application uses a local Flask development server.

## System Testing

Thirteen manual system checks were completed successfully
during development.

Testing covered:

- Revenue calculations
- Branch filtering
- Category filtering
- Combined filtering
- Dynamic chart updates
- Automated business insights
- Management recommendations
- Responsive layout
- Browser console errors

## Project Limitations

- The application uses synthetic sales data.
- The dataset does not represent an actual retail company.
- Revenue does not represent profit because operating costs
  and product costs are not included.
- Business recommendations are rule-based, not AI-generated.
- Simulated revenue patterns cannot establish actual
  customer behaviour or seasonality.
- The application is intended for local demonstration,
  not production deployment.

## Future Enhancements

- Integration with real retail sales data
- Date range filtering
- Profit and cost analysis
- Exportable business reports
- User authentication
- Sales forecasting
- Cloud deployment

## Skills Demonstrated

- Business requirements analysis
- Data generation and validation
- Exploratory data analysis
- SQL querying and aggregation
- Database management
- REST API development
- Frontend and backend integration
- Responsive user interface design
- Business intelligence
- Software testing and documentation

## Project Purpose

This project was developed as a personal technology portfolio
project to demonstrate practical skills in data analysis,
business analysis, information systems and application
development.
