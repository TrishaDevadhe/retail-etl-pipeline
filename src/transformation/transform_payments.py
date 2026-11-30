
import pandas as pd


def transform_payments(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    # 1. Remove exact duplicate payment records
    df = df.drop_duplicates()

    # 2. Standardize order ID
    df["order_id"] = (
        df["order_id"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    # 3. Standardize payment type
    df["payment_type"] = (
        df["payment_type"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    # 4. Convert numeric columns
    numeric_columns = [
        "payment_sequential",
        "payment_installments",
        "payment_value"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # 5. Flag invalid payment records
    df["is_valid_payment"] = (
        (df["payment_value"] > 0)
        & (df["payment_sequential"] > 0)
        & (df["payment_installments"] > 0)
    )

    return df.reset_index(drop=True)
