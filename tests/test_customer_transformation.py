
from src.transformation.transform_customers import transform_customers


def test_customer_transformation():

    sample_data = [
        {
            "customer_id": " ABC123 ",
            "customer_unique_id": " USER123 ",
            "customer_zip_code_prefix": 1234,
            "customer_city": " SAO PAULO ",
            "customer_state": "sp"
        }
    ]

    import pandas as pd

    df = pd.DataFrame(sample_data)

    result = transform_customers(df)

    assert result.iloc[0]["customer_id"] == "abc123"
    assert result.iloc[0]["customer_unique_id"] == "user123"
    assert result.iloc[0]["customer_zip_code_prefix"] == "01234"
    assert result.iloc[0]["customer_city"] == "sao paulo"
    assert result.iloc[0]["customer_state"] == "SP"
