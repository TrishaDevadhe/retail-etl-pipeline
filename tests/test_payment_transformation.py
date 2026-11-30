
import pandas as pd

from src.transformation.transform_payments import transform_payments


def test_payment_transformation():

    df = pd.DataFrame([
        {
            "order_id": " ORDER123 ",
            "payment_sequential": "1",
            "payment_type": " CREDIT_CARD ",
            "payment_installments": "3",
            "payment_value": "250.50"
        }
    ])

    result = transform_payments(df)

    assert result.iloc[0]["order_id"] == "order123"
    assert result.iloc[0]["payment_type"] == "credit_card"
    assert result.iloc[0]["payment_value"] == 250.50
    assert result.iloc[0]["is_valid_payment"] == True


def test_invalid_payment():

    df = pd.DataFrame([
        {
            "order_id": "ORDER456",
            "payment_sequential": "1",
            "payment_type": "voucher",
            "payment_installments": "1",
            "payment_value": "0"
        }
    ])

    result = transform_payments(df)

    assert result.iloc[0]["is_valid_payment"] == False


def test_duplicate_payment_removal():

    df = pd.DataFrame([
        {
            "order_id": "ORDER789",
            "payment_sequential": "1",
            "payment_type": "credit_card",
            "payment_installments": "2",
            "payment_value": "100"
        },
        {
            "order_id": "ORDER789",
            "payment_sequential": "1",
            "payment_type": "credit_card",
            "payment_installments": "2",
            "payment_value": "100"
        }
    ])

    result = transform_payments(df)

    assert len(result) == 1
