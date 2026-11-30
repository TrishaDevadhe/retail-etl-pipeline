
import pandas as pd


def transform_sellers(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    # 1. Remove duplicate seller records
    df = df.drop_duplicates(subset=["seller_id"])

    # 2. Standardize seller ID
    df["seller_id"] = (
        df["seller_id"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    # 3. Standardize city names
    df["seller_city"] = (
        df["seller_city"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    # 4. Standardize state codes
    df["seller_state"] = (
        df["seller_state"]
        .astype("string")
        .str.strip()
        .str.upper()
    )

    # 5. Standardize postal codes
    df["seller_zip_code_prefix"] = (
        df["seller_zip_code_prefix"]
        .astype("string")
        .str.strip()
        .str.zfill(5)
    )

    # 6. Handle missing location values
    for column in ["seller_city", "seller_state"]:
        df[column] = df[column].replace("", pd.NA)

    # 7. Remove records without seller IDs
    df = df.dropna(subset=["seller_id"])

    return df.reset_index(drop=True)
