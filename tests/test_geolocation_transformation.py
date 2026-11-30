
import pandas as pd

from src.transformation.transform_geolocation import transform_geolocation


def test_geolocation_transformation():

    df = pd.DataFrame([{
        "geolocation_zip_code_prefix": 1234,
        "geolocation_lat": "-23.5505",
        "geolocation_lng": "-46.6333",
        "geolocation_city": " SAO PAULO ",
        "geolocation_state": "sp"
    }])

    result = transform_geolocation(df)

    assert result.iloc[0]["geolocation_zip_code_prefix"] == "01234"
    assert result.iloc[0]["geolocation_lat"] == -23.5505
    assert result.iloc[0]["geolocation_lng"] == -46.6333
    assert result.iloc[0]["geolocation_city"] == "sao paulo"
    assert result.iloc[0]["geolocation_state"] == "SP"
    assert result.iloc[0]["is_valid_coordinate"]


def test_invalid_coordinates():

    df = pd.DataFrame([{
        "geolocation_zip_code_prefix": 12345,
        "geolocation_lat": "120",
        "geolocation_lng": "200",
        "geolocation_city": "Unknown",
        "geolocation_state": "SP"
    }])

    result = transform_geolocation(df)

    assert not result.iloc[0]["is_valid_coordinate"]
