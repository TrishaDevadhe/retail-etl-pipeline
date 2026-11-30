
import pandas as pd

from src.transformation.transform_sellers import transform_sellers


def test_seller_transformation():

    df = pd.DataFrame([{
        "seller_id": " SELLER001 ",
        "seller_zip_code_prefix": 1234,
        "seller_city": " SAO PAULO ",
        "seller_state": "sp"
    }])

    result = transform_sellers(df)

    assert result.iloc[0]["seller_id"] == "seller001"
    assert result.iloc[0]["seller_zip_code_prefix"] == "01234"
    assert result.iloc[0]["seller_city"] == "sao paulo"
    assert result.iloc[0]["seller_state"] == "SP"


def test_duplicate_seller_removal():

    df = pd.DataFrame([
        {
            "seller_id": "SELLER001",
            "seller_zip_code_prefix": 1234,
            "seller_city": "Sao Paulo",
            "seller_state": "SP"
        },
        {
            "seller_id": "SELLER001",
            "seller_zip_code_prefix": 1234,
            "seller_city": "Sao Paulo",
            "seller_state": "SP"
        }
    ])

    result = transform_sellers(df)

    assert len(result) == 1
