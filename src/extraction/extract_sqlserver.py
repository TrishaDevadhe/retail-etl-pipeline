
import pandas as pd
from sqlalchemy import inspect

from src.database.connections import get_sqlserver_engine


def get_source_tables():
    """Return all available source tables."""

    engine = get_sqlserver_engine()

    try:
        inspector = inspect(engine)
        return inspector.get_table_names(schema="dbo")
    finally:
        engine.dispose()


def extract_table(table_name, chunksize=10000):
    """Extract a SQL Server table in batches."""

    engine = get_sqlserver_engine()

    try:
        query = f"SELECT * FROM dbo.[{table_name}]"

        chunks = pd.read_sql_query(
            query,
            con=engine,
            chunksize=chunksize
        )

        for chunk in chunks:
            yield chunk

    finally:
        engine.dispose()



if __name__ == "__main__":

    tables = get_source_tables()

    print("Starting full extraction validation...\n")

    for table in tables:

        total_rows = 0

        for batch in extract_table(table, chunksize=10000):
            total_rows += len(batch)

        print(f"{table}: {total_rows:,} rows")

    print("\nExtraction validation completed!")
