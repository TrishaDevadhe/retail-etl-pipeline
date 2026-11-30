
import runpy

from src.run_customer_etl import run_customer_etl
from src.run_warehouse_sql import run_warehouse_sql
from src.validate_warehouse import validate_warehouse


def run_pipeline():

    print("\n====================================")
    print("      RETAIL ETL PIPELINE")
    print("====================================")

    # Step 1: Load customers
    print("\nSTEP 1: CUSTOMER ETL")
    run_customer_etl()

    # Step 2: Load remaining source tables
    print("\nSTEP 2: REMAINING TABLE ETL")
    runpy.run_module(
        "src.run_full_etl",
        run_name="__main__"
    )

    # Step 3: Build analytical warehouse
    print("\nSTEP 3: BUILD DATA WAREHOUSE")
    run_warehouse_sql()

    # Step 4: Validate warehouse
    print("\nSTEP 4: VALIDATE DATA WAREHOUSE")
    validate_warehouse()

    print("\n====================================")
    print("   RETAIL ETL PIPELINE COMPLETED")
    print("====================================")


if __name__ == "__main__":
    run_pipeline()
