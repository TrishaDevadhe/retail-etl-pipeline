
import pandas as pd


def transform_orders(df: pd.DataFrame) -> pd.DataFrame:
    """Clean orders and derive delivery metrics."""

    df = df.copy()

    # 1. Remove duplicate order records
    df = df.drop_duplicates(subset=["order_id"])

    # 2. Standardize order identifiers
    df["order_id"] = (
        df["order_id"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    # 3. Standardize order status
    df["order_status"] = (
        df["order_status"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    # 4. Convert timestamp columns
    date_columns = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for column in date_columns:
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )

    # 5. Calculate actual delivery duration in days
    df["delivery_days"] = (
        df["order_delivered_customer_date"]
        - df["order_purchase_timestamp"]
    ).dt.total_seconds() / 86400

    # 6. Calculate delivery difference
    df["delivery_delay_days"] = (
        df["order_delivered_customer_date"]
        - df["order_estimated_delivery_date"]
    ).dt.total_seconds() / 86400

    # 7. Classify delivery performance
    df["delivery_performance"] = "not_delivered"

    delivered = df["order_delivered_customer_date"].notna()

    df.loc[
        delivered & (df["delivery_delay_days"] <= 0),
        "delivery_performance"
    ] = "on_time"

    df.loc[
        delivered & (df["delivery_delay_days"] > 0),
        "delivery_performance"
    ] = "delayed"

    return df.reset_index(drop=True)
