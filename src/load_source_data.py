
import pandas as pd
import pyodbc
from pathlib import Path
DATA_DIR = Path("data/raw/olist")
BATCH_SIZE = 5000

CONNECTION_STRING = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=retail_ops_db;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)
TABLE_MAPPING = {
    "customers": "olist_customers_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "category_translation": "product_category_name_translation.csv"
}
def convert_value(value):
    """Convert Pandas/NumPy values to Python DB-compatible values."""
    if pd.isna(value):
        return None
    if isinstance(value, pd.Timestamp):
        return value.to_pydatetime()
    if hasattr(value, "item"):
        return value.item()
    return value
def load_table(cursor, table_name, csv_file):
    file_path = DATA_DIR / csv_file

    print(f"\nLoading table: {table_name}")
    print(f"Source file: {csv_file}")

    total_loaded = 0

    for chunk in pd.read_csv(
        file_path,
        chunksize=BATCH_SIZE,
        encoding="utf-8-sig",
        low_memory=False
    ):

        columns = list(chunk.columns)

        column_sql = ", ".join(f"[{col}]" for col in columns)
        placeholders = ", ".join("?" for _ in columns)

        insert_sql = (
            f"INSERT INTO dbo.[{table_name}] "
            f"({column_sql}) VALUES ({placeholders})"
        )

        records = [
            tuple(convert_value(value) for value in row)
            for row in chunk.itertuples(index=False, name=None)
        ]

        cursor.executemany(insert_sql, records)

        total_loaded += len(records)

        print(f"Loaded: {total_loaded:,} records", end="\r")

    print(f"\nCompleted {table_name}: {total_loaded:,} records")

    return total_loaded


def main():

    connection = None

    try:
        connection = pyodbc.connect(
            CONNECTION_STRING,
            autocommit=False
        )

        cursor = connection.cursor()
        cursor.fast_executemany = True

        # Safety check: never accidentally append duplicate data
        cursor.execute("""
            SELECT
                SUM(row_count)
            FROM (
                SELECT SUM(p.rows) AS row_count
                FROM sys.tables t
                JOIN sys.partitions p
                    ON t.object_id = p.object_id
                WHERE p.index_id IN (0, 1)
                AND t.is_ms_shipped = 0
                GROUP BY t.object_id
            ) AS table_counts
        """)

        existing_rows = cursor.fetchone()[0] or 0

        if existing_rows > 0:
            raise RuntimeError(
                "Source tables are not empty. "
                "Stopping to prevent duplicate loading."
            )

        print("Connected to retail_ops_db")
        print("\nStarting Olist data loading...\n")

        results = {}

        for table_name, csv_file in TABLE_MAPPING.items():

            loaded = load_table(
                cursor,
                table_name,
                csv_file
            )

            connection.commit()
            results[table_name] = loaded

        print("\n" + "=" * 55)
        print("ALL TABLES LOADED SUCCESSFULLY")
        print("=" * 55)

        for table, count in results.items():
            print(f"{table:<25} {count:>12,}")

        print("-" * 55)
        print(f"TOTAL RECORDS: {sum(results.values()):,}")

    except Exception as error:

        if connection:
            connection.rollback()

        print("\nLOADING FAILED!")
        print("Error:", error)
        print(
            "Some earlier batches may already be committed. "
            "Do not rerun blindly; inspect SQL Server counts first."
        )

        raise

    finally:

        if connection:
            connection.close()


if __name__ == "__main__":
    main()
