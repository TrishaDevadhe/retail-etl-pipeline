
import pandas as pd

from src.transformation.transform_order_items import transform_order_items


def test_order_items_transformation():

    df = pd.DataFrame([
        {
            "order_id": " ORDER123 ",
            "order_item_id": "1",
            "product_id": " PROD001 ",
            "seller_id": " SELL001 ",
            "shipping_limit_date": "2026-01-05",
            "price": "100.50",
            "freight_value": "20.00"
        }
    ])

    result = transform_order_items(df)

    assert result.iloc[0]["order_id"] == "order123"
    assert result.iloc[0]["product_id"] == "prod001"
    assert result.iloc[0]["seller_id"] == "sell001"
    assert result.iloc[0]["total_item_value"] == 120.50
    assert result.iloc[0]["is_valid_record"] == True


def test_invalid_financial_record():

    df = pd.DataFrame([
        {
            "order_id": "ORDER456",
            "order_item_id": "1",
            "product_id": "PROD002",
            "seller_id": "SELL002",
            "shipping_limit_date": "2026-01-05",
            "price": "-50",
            "freight_value": "10"
        }
    ])

    result = transform_order_items(df)

    assert result.iloc[0]["is_valid_record"] == False


def test_duplicate_order_items():

    df = pd.DataFrame([
        {
            "order_id": "ORDER789",
            "order_item_id": "1",
            "product_id": "PROD003",
            "seller_id": "SELL003",
            "shipping_limit_date": "2026-01-05",
            "price": "100",
            "freight_value": "10"
        },
        {
            "order_id": "ORDER789",
            "order_item_id": "1",
            "product_id": "PROD003",
            "seller_id": "SELL003",
            "shipping_limit_date": "2026-01-05",
            "price": "100",
            "freight_value": "10"
        }
    ])

    result = transform_order_items(df)

    assert len(result) == 1
