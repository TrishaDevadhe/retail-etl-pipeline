
from src.database.connections import get_postgres_engine


def validate_warehouse():

    engine = get_postgres_engine()

    checks = {

        # FACT TABLE CHECKS
        "Fact table is not empty": """
            SELECT CASE WHEN COUNT(*) > 0 THEN 0 ELSE 1 END
            FROM fact_sales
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

        # DIMENSION INTEGRITY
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
        """,

        # SALES AGGREGATION
        "Daily and category sales reconcile": """
            SELECT CASE
                WHEN ABS(
                    (SELECT COALESCE(SUM(total_sales_value), 0)
                     FROM agg_daily_sales)
                    -
                    (SELECT COALESCE(SUM(total_sales_value), 0)
                     FROM agg_category_sales)
                ) < 0.01
                THEN 0 ELSE 1
            END
        """,

        "Daily sales item count matches fact table": """
            SELECT CASE
                WHEN (SELECT COALESCE(SUM(total_items_sold), 0)
                      FROM agg_daily_sales)
                   = (SELECT COUNT(*) FROM fact_sales)
                THEN 0 ELSE 1
            END
        """,

        # CUSTOMER AGGREGATION
        "Customer metrics reconcile with fact orders": """
            SELECT CASE
                WHEN (SELECT COALESCE(SUM(total_orders), 0)
                      FROM agg_customer_metrics)
                   = (SELECT COUNT(DISTINCT order_id)
                      FROM fact_sales)
                THEN 0 ELSE 1
            END
        """,

        # PAYMENT AGGREGATION
        "Payment transaction count reconciles": """
            SELECT CASE
                WHEN (SELECT total_payment_transactions
                      FROM agg_payment_metrics)
                   = (SELECT COUNT(*)
                      FROM stg_payments
                      WHERE is_valid_payment = TRUE)
                THEN 0 ELSE 1
            END
        """,

        "Payment value reconciles with staging": """
            SELECT CASE
                WHEN ABS(
                    (SELECT total_payment_value
                     FROM agg_payment_metrics)
                    -
                    (SELECT COALESCE(SUM(payment_value), 0)
                     FROM stg_payments
                     WHERE is_valid_payment = TRUE)
                ) < 0.01
                THEN 0 ELSE 1
            END
        """,

        "Payment type totals reconcile": """
            SELECT CASE
                WHEN (SELECT COUNT(*) FROM agg_payment_type)
                     > 0
                 AND ABS(
                    (SELECT COALESCE(SUM(total_payment_value), 0)
                     FROM agg_payment_type)
                    -
                    (SELECT total_payment_value
                     FROM agg_payment_metrics)
                 ) < 0.01
                THEN 0 ELSE 1
            END
        """,

        # SHIPMENT AGGREGATION
        "Shipment total orders reconcile": """
            SELECT CASE
                WHEN (SELECT total_orders
                      FROM agg_shipment_metrics)
                   = (SELECT COUNT(*)
                      FROM int_orders_enriched)
                THEN 0 ELSE 1
            END
        """,

        "Delivery status counts reconcile": """
            SELECT CASE
                WHEN (SELECT COALESCE(SUM(total_orders), 0)
                      FROM agg_delivery_status)
                   = (SELECT COUNT(*)
                      FROM int_orders_enriched)
                THEN 0 ELSE 1
            END
        """,

        "Shipment performance counts reconcile": """
            SELECT CASE
                WHEN (SELECT on_time_orders
                      FROM agg_shipment_metrics)
                   = (SELECT COUNT(*)
                      FROM int_orders_enriched
                      WHERE delivery_performance = 'on_time')
                 AND (SELECT delayed_orders
                      FROM agg_shipment_metrics)
                   = (SELECT COUNT(*)
                      FROM int_orders_enriched
                      WHERE delivery_performance = 'delayed')
                 AND (SELECT not_delivered_orders
                      FROM agg_shipment_metrics)
                   = (SELECT COUNT(*)
                      FROM int_orders_enriched
                      WHERE delivery_performance = 'not_delivered')
                THEN 0 ELSE 1
            END
        """
    }

    try:
        with engine.connect() as connection:

            print("\\nRETAIL WAREHOUSE DATA QUALITY REPORT")
            print("=" * 55)

            fact_count = connection.exec_driver_sql(
                "SELECT COUNT(*) FROM fact_sales"
            ).scalar()

            print(f"Fact sales records: {fact_count:,}")
            print("-" * 55)

            passed_count = 0
            failed_count = 0

            for description, query in checks.items():

                result = connection.exec_driver_sql(query).scalar()

                passed = result == 0

                status = "PASS" if passed else "FAIL"

                print(
                    f"{status}: {description} | Issues: {result}"
                )

                if passed:
                    passed_count += 1
                else:
                    failed_count += 1

            print("-" * 55)
            print(f"Total checks: {len(checks)}")
            print(f"Passed: {passed_count}")
            print(f"Failed: {failed_count}")

            if failed_count > 0:
                raise RuntimeError(
                    "Warehouse data quality validation failed!"
                )

            print("\\nALL WAREHOUSE CHECKS PASSED!")

    finally:
        engine.dispose()


if __name__ == "__main__":
    validate_warehouse()
