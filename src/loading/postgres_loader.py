
import pandas as pd

from src.database.connections import get_postgres_engine


def load_dataframe(
    df: pd.DataFrame,
    table_name: str,
    if_exists: str = "append"
) -> int:
    """
    Load a Pandas DataFrame into PostgreSQL.
    Returns the number of rows loaded.
    """

    if df.empty:
        print(f"No records to load into {table_name}")
        return 0

    engine = get_postgres_engine()

    try:
        rows_loaded = df.to_sql(
            name=table_name,
            con=engine,
            schema="public",
            if_exists=if_exists,
            index=False,
            chunksize=5000,
            method="multi"
        )

        print(
            f"Loaded {len(df):,} rows into {table_name}"
        )

        return len(df)

    finally:
        engine.dispose()
