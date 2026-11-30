
from src.database.connections import get_postgres_engine


def validate_warehouse():

    engine = get_postgres_engine()

    checks = {
        "Fact table is not empty": """
            SELECT COUNT(*) FROM fact_sales
        """,

        "No duplicate order items": """
            SELECT COUNT(*)
            FROM (
                SELECT order_id, order_item_id
                FROM fact_sales
                GROUP BY order_id, order_item_id
                HAVING COUNT(*) > 1
            ) duplicates
        """,

        "No null dimension keys": """
            SELECT COUNT(*)
            FROM fact_sales
            WHERE customer_key IS NULL
               OR product_key IS NULL
               OR seller_key IS NULL
               OR date_key IS NULL
        """,

        "No orphan customer keys": """
            SELECT COUNT(*)
            FROM fact_sales f
            LEFT JOIN dim_customers d
                ON f.customer_key = d.customer_key
            WHERE d.customer_key IS NULL
        """,

        "No orphan product keys": """
            SELECT COUNT(*)
            FROM fact_sales f
            LEFT JOIN dim_products d
                ON f.product_key = d.product_key
            WHERE d.product_key IS NULL
        """,

        "No orphan seller keys": """
            SELECT COUNT(*)
            FROM fact_sales f
            LEFT JOIN dim_sellers d
                ON f.seller_key = d.seller_key
            WHERE d.seller_key IS NULL
        """,

        "No orphan date keys": """
            SELECT COUNT(*)
            FROM fact_sales f
            LEFT JOIN dim_date d
                ON f.date_key = d.date_key
            WHERE d.date_key IS NULL
        """
    }

    try:
        with engine.connect() as connection:

            print("\nWAREHOUSE DATA QUALITY REPORT")
            print("=" * 45)

            fact_count = connection.exec_driver_sql(
                "SELECT COUNT(*) FROM fact_sales"
            ).scalar()

            print(f"Fact sales records: {fact_count:,}")

            if fact_count == 0:
                raise RuntimeError("Fact sales table is empty!")

            for description, query in checks.items():

                result = connection.exec_driver_sql(query).scalar()

                if description == "Fact table is not empty":
                    passed = result > 0
                else:
                    passed = result == 0

                status = "PASS" if passed else "FAIL"

                print(f"{status}: {description} | Issues: {result}")

                if not passed:
                    raise RuntimeError(
                        f"Warehouse validation failed: {description}"
                    )

            print("\nALL WAREHOUSE CHECKS PASSED!")

    finally:
        engine.dispose()


if __name__ == "__main__":
    validate_warehouse()
