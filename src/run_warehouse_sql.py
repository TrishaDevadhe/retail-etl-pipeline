
from pathlib import Path

from src.database.connections import get_postgres_engine


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SQL_DIRECTORY = PROJECT_ROOT / "sql"

SQL_FILES = [
    "01_create_int_orders_enriched.sql",
    "02_create_int_order_items_enriched.sql",
    "03_create_dim_customers.sql",
    "04_create_dim_products.sql",
    "05_create_dim_sellers.sql",
    "06_create_dim_date.sql",
    "07_create_fact_sales.sql",
    "08_create_agg_daily_sales.sql",
    "09_create_agg_category_sales.sql",
    "10_create_agg_customer_metrics.sql",
    "11_create_agg_payment_metrics.sql",
    "12_create_agg_payment_type.sql",
    "11_create_agg_payment_metrics.sql",
    "12_create_agg_payment_type.sql",
    "13_create_agg_shipment_metrics.sql",
    "14_create_agg_delivery_status.sql",

]



def run_warehouse_sql():

    engine = get_postgres_engine()

    try:
        with engine.begin() as connection:

            for filename in SQL_FILES:

                file_path = SQL_DIRECTORY / filename

                print(f"\nExecuting: {filename}")

                sql_query = file_path.read_text(encoding="utf-8")

                connection.exec_driver_sql(sql_query)

                print(f"Completed: {filename}")

        print("\nWarehouse SQL execution completed successfully!")

    finally:
        engine.dispose()


if __name__ == "__main__":
    run_warehouse_sql()
