
from src.extraction.extract_sqlserver import extract_table
from src.transformation.transform_customers import transform_customers
from src.loading.postgres_loader import load_dataframe


def run_customer_etl():

    source_table = "customers"
    target_table = "stg_customers"

    total_extracted = 0
    total_transformed = 0
    total_loaded = 0

    batch_number = 0

    print("\nStarting Customer ETL Pipeline")
    print("--------------------------------")

    for batch in extract_table(source_table, chunksize=10000):

        batch_number += 1

        print(f"\nProcessing batch {batch_number}")

        # 1. Extracted records
        total_extracted += len(batch)
        print("Extracted:", len(batch))

        # 2. Transform records
        transformed_batch = transform_customers(batch)
        total_transformed += len(transformed_batch)
        print("Transformed:", len(transformed_batch))

        # 3. Load into PostgreSQL
        # Replace table only for the first batch.
        # Append all subsequent batches.
        load_mode = "replace" if batch_number == 1 else "append"

        loaded = load_dataframe(
            transformed_batch,
            target_table,
            if_exists=load_mode
        )

        total_loaded += loaded

    print("\n--------------------------------")
    print("CUSTOMER ETL COMPLETED")
    print("--------------------------------")
    print("Total extracted:", total_extracted)
    print("Total transformed:", total_transformed)
    print("Total loaded:", total_loaded)


if __name__ == "__main__":
    run_customer_etl()
