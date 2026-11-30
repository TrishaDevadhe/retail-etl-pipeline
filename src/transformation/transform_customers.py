
import pandas as pd


def transform_customers(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and standardize customer data.
    """

    df = df.copy()

    # 1. Remove duplicate customer records
    df = df.drop_duplicates(subset=["customer_id"])

    # 2. Standardize customer IDs
    df["customer_id"] = (
        df["customer_id"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    df["customer_unique_id"] = (
        df["customer_unique_id"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    # 3. Standardize city names
    df["customer_city"] = (
        df["customer_city"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    # 4. Standardize state codes
    df["customer_state"] = (
        df["customer_state"]
        .astype("string")
        .str.strip()
        .str.upper()
    )

    # 5. Convert postal code to string
    df["customer_zip_code_prefix"] = (
        df["customer_zip_code_prefix"]
        .astype("string")
        .str.strip()
        .str.zfill(5)
    )

    # 6. Handle missing values in location fields
    location_columns = [
        "customer_city",
        "customer_state"
    ]

    for column in location_columns:
        df[column] = df[column].replace("", pd.NA)

    # 7. Remove records without customer IDs
    df = df.dropna(subset=["customer_id"])

    return df.reset_index(drop=True)
