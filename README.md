# Retail ETL Pipeline

An end-to-end, Dockerized retail data engineering pipeline that extracts transactional data from Microsoft SQL Server, transforms and cleanses it, and loads analytics-ready data into PostgreSQL.

The project implements an automated ETL workflow using Python, Docker and Apache Airflow, with pytest-based testing and GitHub Actions CI.

## Project Overview

The objective is to build a reliable retail data pipeline that transforms operational data into structured analytical datasets.

The pipeline supports four major business reporting areas:

- Sales analysis
- Customer behaviour analysis
- Payment monitoring
- Shipment performance analysis

## Technology Stack

| Component | Technology |
|---|---|
| Source database | Microsoft SQL Server |
| Destination database | PostgreSQL 16 |
| Programming language | Python 3.12 |
| Data processing | Pandas, SQLAlchemy |
| Orchestration | Apache Airflow |
| Containerization | Docker and Docker Compose |
| Testing | pytest |
| CI/CD | GitHub Actions |
| Version control | Git and GitHub |

## Architecture

```text
             SOURCE SYSTEM
          Microsoft SQL Server
             retail_ops_db
                   |
                   v
             DATA EXTRACTION
             Python / SQLAlchemy
                   |
                   v
          DATA TRANSFORMATION
       Cleansing | Standardization
       Deduplication | Type Casting
       Null Handling | Data Validation
                   |
                   v
             STAGING LAYER
              PostgreSQL
                   |
                   v
           INTERMEDIATE LAYER
          Enriched Orders
        Enriched Order Items
                   |
                   v
            DATA WAREHOUSE
          Dimensions and Facts
                   |
                   v
           REPORTING LAYER
       Sales | Customers | Payments
              Shipments
                   |
                   v
           BUSINESS ANALYTICS
```

Apache Airflow orchestrates the ETL workflow, while Docker provides the containerized execution environment. GitHub Actions runs automated tests on pushes and pull requests.

## Database Configuration

**Source Database**

- Database: `retail_ops_db`
- Platform: Microsoft SQL Server

**Destination Database**

- Database: `retail_analytics_db`
- Platform: PostgreSQL

## Data Processing

The pipeline extracts and processes the following source entities:

- Customers
- Products
- Orders
- Order items
- Payments
- Reviews
- Sellers
- Geolocation
- Category translation

### Transformation Operations

- Data type conversion
- Null handling
- Data standardization
- Duplicate removal
- Invalid record handling
- Business entity joins
- Derived analytical columns
- Data quality validation

## Data Warehouse Architecture

### 1. Staging Layer

- `stg_customers`
- `stg_products`
- `stg_orders`
- `stg_order_items`
- `stg_payments`
- `stg_reviews`
- `stg_sellers`
- `stg_geolocation`
- `stg_geolocation_deduplicated`

### 2. Intermediate Layer

- `int_orders_enriched`
- `int_order_items_enriched`

### 3. Dimension Layer

- `dim_customers`
- `dim_products`
- `dim_sellers`
- `dim_date`

### 4. Fact Layer

- `fact_sales`

The sales fact table uses an order-item grain and contains customer, product, seller and date dimension keys alongside sales and delivery measures.

### 5. Reporting Layer

| Reporting table | Business purpose |
|---|---|
| `agg_daily_sales` | Daily sales analysis |
| `agg_category_sales` | Category-wise sales analysis |
| `agg_customer_metrics` | Customer purchase behaviour |
| `agg_payment_metrics` | Overall payment monitoring |
| `agg_payment_type` | Payment method analysis |
| `agg_shipment_metrics` | Overall shipment performance |
| `agg_delivery_status` | Delivery status analysis |

## ETL Workflow

The master ETL pipeline executes the following operations:

1. Extract and load customer data.
2. Extract and transform the remaining source entities.
3. Load transformed data into PostgreSQL staging tables.
4. Execute warehouse SQL transformations.
5. Build dimensions and fact tables.
6. Generate reporting aggregates.
7. Execute warehouse data quality checks.

The warehouse SQL execution is managed by:

`src/run_warehouse_sql.py`

The master pipeline is managed by:

`src/run_pipeline.py`

## Apache Airflow Orchestration

The Airflow DAG is named:

`retail_etl_pipeline`

It contains four tasks:

1. `load_customers`
2. `load_remaining_tables`
3. `build_warehouse`
4. `validate_warehouse`

The tasks execute sequentially with retry configuration.

## Docker Setup

### Prerequisites

- Docker Desktop
- Python 3.12
- Git
- SQL Server with the source database configured
- Apache Airflow environment

### Environment Configuration

Create a local `.env` file using `.env.example`.

Configure the SQL Server and PostgreSQL connection credentials.

Never commit `.env` or expose database passwords in the repository.

### Build the ETL Image

```powershell
docker build -t retail-etl:latest .
```

### Verify the Image

```powershell
docker images retail-etl
```

The PostgreSQL database and Airflow services are configured separately through their respective Docker Compose environments.

## Testing

The project uses pytest for automated testing.

Run tests locally:

```powershell
python -m pytest tests/ -v
```

Run tests inside Docker:

```powershell
docker run --rm --entrypoint python retail-etl:latest -m pytest tests/ -v
```

### Warehouse Data Quality Validation

```powershell
python -m src.validate_warehouse
```

The validation suite includes checks for:

- Fact table completeness
- Duplicate order items
- Null dimension keys
- Orphan dimension references
- Sales aggregation reconciliation
- Customer metrics reconciliation
- Payment reconciliation
- Shipment reconciliation

Latest verified results:

- 16 warehouse validation checks passed.
- 17 pytest tests passed.

## CI/CD Integration

GitHub Actions is configured in:

`.github/workflows/ci.yml`

The workflow runs on:

- Pushes to `master`
- Pull requests targeting `master`

The workflow performs:

1. Repository checkout.
2. Python environment setup.
3. Dependency installation.
4. Automated pytest execution.

## Project Structure

```text
retail-etl-pipeline/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── sql/
│   ├── 01_create_int_orders_enriched.sql
│   ├── 02_create_int_order_items_enriched.sql
│   ├── 03_create_dim_customers.sql
│   ├── 04_create_dim_products.sql
│   ├── 05_create_dim_sellers.sql
│   ├── 06_create_dim_date.sql
│   ├── 07_create_fact_sales.sql
│   └── 08_to_14_reporting_sql_scripts.sql
│
├── src/
│   ├── database/
│   ├── extraction/
│   ├── transformation/
│   ├── loading/
│   ├── run_customer_etl.py
│   ├── run_full_etl.py
│   ├── run_warehouse_sql.py
│   ├── run_pipeline.py
│   └── validate_warehouse.py
│
├── tests/
│
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Verified Project Results

| Metric | Verified result |
|---|---:|
| Customer records | 99,441 |
| Product records | 32,951 |
| Order records | 99,441 |
| Order item records | 112,650 |
| Payment records | 103,886 |
| Review records | 99,224 |
| Seller records | 3,095 |
| Geolocation records loaded | 752,488 |
| Reporting tables | 7 |
| Pytest tests passed | 17 |
| Warehouse checks passed | 16 |

## Repository

GitHub: https://github.com/TrishaDevadhe/retail-etl-pipeline

## Project Objective

This project demonstrates an end-to-end data engineering workflow covering database connectivity, ETL development, data transformation, warehouse modelling, containerization, orchestration, automated testing and CI/CD integration.