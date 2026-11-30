
import pandas as pd


def transform_order_items(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    # 1. Remove duplicate order-item records
    df = df.drop_duplicates(
        subset=["order_id", "order_item_id"]
    )

    # 2. Standardize identifiers
    for column in ["order_id", "product_id", "seller_id"]:
        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
            .str.lower()
        )

    # 3. Convert numeric columns
    numeric_columns = [
        "order_item_id",
        "price",
        "freight_value"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # 4. Convert shipping date
    df["shipping_limit_date"] = pd.to_datetime(
        df["shipping_limit_date"],
        errors="coerce"
    )

    # 5. Calculate total item value
    df["total_item_value"] = (
        df["price"] + df["freight_value"]
    )

    # 6. Flag invalid financial records
    df["is_valid_record"] = (
        (df["price"] > 0)
        & (df["freight_value"] >= 0)
        & df["order_item_id"].notna()
    )

    return df.reset_index(drop=True)
