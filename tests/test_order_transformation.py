
import pandas as pd

from src.transformation.transform_orders import transform_orders


def test_order_transformation():

    df = pd.DataFrame([{
        "order_id": " ABC123 ",
        "order_status": " DELIVERED ",
        "order_purchase_timestamp": "2026-01-01 10:00:00",
        "order_approved_at": "2026-01-01 11:00:00",
        "order_delivered_carrier_date": "2026-01-02 10:00:00",
        "order_delivered_customer_date": "2026-01-04 10:00:00",
        "order_estimated_delivery_date": "2026-01-03 10:00:00"
    }])

    result = transform_orders(df)

    assert result.iloc[0]["order_id"] == "abc123"
    assert result.iloc[0]["order_status"] == "delivered"
    assert result.iloc[0]["delivery_days"] == 3.0
    assert result.iloc[0]["delivery_delay_days"] == 1.0
    assert result.iloc[0]["delivery_performance"] == "delayed"


def test_undelivered_order():

    df = pd.DataFrame([{
        "order_id": "ORD002",
        "order_status": "shipped",
        "order_purchase_timestamp": "2026-01-01",
        "order_approved_at": "2026-01-01",
        "order_delivered_carrier_date": "2026-01-02",
        "order_delivered_customer_date": None,
        "order_estimated_delivery_date": "2026-01-05"
    }])

    result = transform_orders(df)

    assert pd.isna(result.iloc[0]["delivery_days"])
    assert result.iloc[0]["delivery_performance"] == "not_delivered"
