
import pandas as pd

from src.transformation.transform_reviews import transform_reviews


def test_review_transformation():

    df = pd.DataFrame([{
        "review_id": " REV001 ",
        "order_id": " ORDER001 ",
        "review_score": "5",
        "review_comment_title": " Great ",
        "review_comment_message": " Excellent service ",
        "review_creation_date": "2026-01-01 10:00:00",
        "review_answer_timestamp": "2026-01-02 10:00:00"
    }])

    result = transform_reviews(df)

    assert result.iloc[0]["review_id"] == "rev001"
    assert result.iloc[0]["order_id"] == "order001"
    assert result.iloc[0]["review_score"] == 5
    assert result.iloc[0]["is_valid_review"]
    assert result.iloc[0]["review_comment_title"] == "Great"
    assert result.iloc[0]["response_time_hours"] == 24


def test_invalid_review_score():

    df = pd.DataFrame([{
        "review_id": "REV002",
        "order_id": "ORDER002",
        "review_score": "8",
        "review_comment_title": None,
        "review_comment_message": None,
        "review_creation_date": "2026-01-01",
        "review_answer_timestamp": "2026-01-02"
    }])

    result = transform_reviews(df)

    assert not result.iloc[0]["is_valid_review"]
    assert pd.isna(result.iloc[0]["review_comment_title"])
