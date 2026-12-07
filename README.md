# End-to-End Retail ETL Pipeline

## Project Overview

This project demonstrates an end-to-end Retail Data Engineering ETL pipeline using Python, SQL, SQLite, and PySpark components.

The pipeline extracts retail order data from CSV files, performs data cleaning and validation, transforms business data, and loads processed records into a SQLite database for analytics.

The project also includes automated unit tests and SQL queries for business reporting.

## Project Objectives

- Build an end-to-end ETL workflow.
- Extract retail data from CSV files.
- Clean and validate incoming records.
- Identify duplicate and invalid records.
- Calculate revenue for completed orders.
- Load processed data into a SQLite database.
- Perform SQL-based business analytics.
- Validate pipeline functionality using automated tests.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | ETL development |
| SQL | Data analysis |
| SQLite | Database storage |
| PySpark | Distributed data transformation component |
| Pandas | Data processing |
| Pytest | Unit testing |
| Git & GitHub | Version control |

## Project Architecture

```text
             Retail Orders CSV
                     |
                     v
               DATA EXTRACTION
                     |
                     v
              DATA VALIDATION
                     |
                     v
              DATA TRANSFORMATION
                     |
                     v
                DATA LOADING
                     |
                     v
               SQLite Database
                     |
                     v
                SQL ANALYTICS
                     |
                     v
              Business Insights
```

## Repository Structure

```text
end-to-end-retail-etl-pipeline/
│
├── config/
│   └── config.py
│
├── data/
│   └── orders.csv
│
├── output/
│   ├── processed_orders.csv
│   └── retail_analytics.db
│
├── screenshots/
│   ├── etl-success.png
│   ├── pytest-results.png
│   └── sql-analytics.png
│
├── sql/
│   ├── analytics.sql
│   └── schema.sql
│
├── src/
│   ├── extract/
│   ├── transform/
│   ├── load/
│   └── etl.py
│
├── tests/
│   ├── test_etl.py
│   └── test_pipeline.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ETL Process

### 1. Extract

- Read retail order records from CSV files.
- Load source data using Python.
- Prepare records for validation and transformation.

### 2. Transform

- Validate order IDs.
- Identify duplicate orders.
- Validate order status.
- Check quantity and unit price.
- Calculate revenue for completed orders.
- Assign zero revenue to cancelled and returned orders.
- Separate rejected records from valid records.

### 3. Load

- Create the SQLite database table.
- Load validated retail order records.
- Store processed data for analytical queries.

## Data Quality and Validation

The pipeline implements the following validation rules:

| Validation | Rule |
|---|---|
| Order ID | Must not be empty |
| Duplicate Records | Duplicate order IDs are rejected |
| Order Status | Must be completed, cancelled, or returned |
| Quantity | Must be greater than zero |
| Unit Price | Must not be negative |
| Completed Orders | Revenue is calculated |
| Cancelled Orders | Revenue is zero |
| Returned Orders | Revenue is zero |

## SQL Analytics

The project includes SQL queries for retail business analysis.

### Category-wise Revenue

```sql
SELECT
    category,
    SUM(revenue) AS total_revenue
FROM orders
WHERE status = 'completed'
GROUP BY category
ORDER BY total_revenue DESC;
```

### Product-wise Revenue

```sql
SELECT
    product,
    SUM(revenue) AS total_revenue
FROM orders
WHERE status = 'completed'
GROUP BY product
ORDER BY total_revenue DESC;
```

### Daily Sales Analysis

```sql
SELECT
    order_date,
    COUNT(*) AS total_orders,
    SUM(revenue) AS total_revenue
FROM orders
WHERE status = 'completed'
GROUP BY order_date
ORDER BY order_date;
```

## Project Execution Results

Sample execution from the current project:

| Metric | Result |
|---|---:|
| Extracted Rows | 10 |
| Loaded Rows | 10 |
| Rejected Rows | 0 |
| Completed Sales | INR 6,882.00 |
| ETL Status | SUCCESS |

## Execution Screenshots

### ETL Pipeline Execution

![ETL Execution](screenshots/etl-success.png)

### Automated Test Results

![Pytest Results](screenshots/pytest-results.png)

### SQL Analytics Results

![SQL Analytics](screenshots/sql-analytics.png)

## Installation and Execution

### Step 1: Clone Repository

```bash
git clone https://github.com/KuchiHemani/end-to-end-retail-etl-pipeline.git
```

### Step 2: Navigate to Project

```bash
cd end-to-end-retail-etl-pipeline
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Environment

Windows:

```powershell
.\venv\Scripts\Activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run ETL Pipeline

```bash
python main.py
```

### Step 7: Run Unit Tests

```bash
python -m pytest -v
```

## Testing

The project includes automated tests for:

- Completed order revenue calculation.
- Cancelled order revenue validation.
- Returned order revenue validation.
- Duplicate order detection.
- Invalid quantity validation.
- Invalid order status validation.
- Negative price validation.

## Future Enhancements

- Integrate AWS S3 for cloud data storage.
- Use AWS Glue for managed ETL workflows.
- Use Amazon Athena for cloud-based SQL analytics.
- Add Apache Airflow for pipeline orchestration.
- Implement data quality monitoring and logging.

## Author

**Hemani K**

Aspiring Data Engineer

Skills: Python | SQL | PySpark | AWS | ETL | SQLite | Data Analytics

GitHub: https://github.com/KuchiHemani
