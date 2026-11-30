
from src.extraction.extract_sqlserver import extract_table
from src.loading.postgres_loader import load_dataframe

from src.transformation.transform_customers import transform_customers
from src.transformation.transform_products import transform_products
from src.transformation.transform_orders import transform_orders
from src.transformation.transform_order_items import transform_order_items
from src.transformation.transform_payments import transform_payments
from src.transformation.transform_reviews import transform_reviews
from src.transformation.transform_sellers import transform_sellers
from src.transformation.transform_geolocation import transform_geolocation


def transform_batch(table_name, batch, translations=None):

    transformations = {
        "customers": lambda df: transform_customers(df),
        "products": lambda df: transform_products(df, translations),
        "orders": lambda df: transform_orders(df),
        "order_items": lambda df: transform_order_items(df),
        "order_payments": lambda df: transform_payments(df),
        "order_reviews": lambda df: transform_reviews(df),
        "sellers": lambda df: transform_sellers(df),
        "geolocation": lambda df: transform_geolocation(df)
    }

    return transformations[table_name](batch)


def run_table_etl(source_table, target_table, translations=None):

    print(f"\nStarting ETL: {source_table} -> {target_table}")

    total_extracted = 0
    total_transformed = 0
    total_loaded = 0
    batch_number = 0

    for batch in extract_table(source_table, chunksize=10000):

        batch_number += 1

        transformed = transform_batch(
            source_table,
            batch,
            translations
        )

        load_mode = "replace" if batch_number == 1 else "append"

        loaded = load_dataframe(
            transformed,
            target_table,
            if_exists=load_mode
        )

        total_extracted += len(batch)
        total_transformed += len(transformed)
        total_loaded += loaded

        print(
            f"Batch {batch_number}: "
            f"Extracted={len(batch)}, "
            f"Transformed={len(transformed)}, "
            f"Loaded={loaded}"
        )

    print(f"\nCompleted: {source_table}")
    print("Extracted:", total_extracted)
    print("Transformed:", total_transformed)
    print("Loaded:", total_loaded)


if __name__ == "__main__":

    print("Retail ETL Pipeline")
    print("===================")

    # Load category translations once
    translation_batches = list(
        extract_table("category_translation")
    )

    import pandas as pd
    translations = pd.concat(
        translation_batches,
        ignore_index=True
    )

    # Process smaller dimension and transaction tables first
    table_mapping = [
        ("products", "stg_products"),
        ("orders", "stg_orders"),
        ("order_items", "stg_order_items"),
        ("order_payments", "stg_payments"),
        ("order_reviews", "stg_reviews"),
        ("sellers", "stg_sellers"),
        ("geolocation", "stg_geolocation")
    ]

    for source, target in table_mapping:
        run_table_etl(
            source,
            target,
            translations
        )

    print("\nAll configured ETL jobs completed.")
