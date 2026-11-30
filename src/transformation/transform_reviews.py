
import pandas as pd


def transform_reviews(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    # 1. Remove exact duplicate records
    df = df.drop_duplicates()

    # 2. Standardize identifiers
    for column in ["review_id", "order_id"]:
        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
            .str.lower()
        )

    # 3. Convert review score
    df["review_score"] = pd.to_numeric(
        df["review_score"],
        errors="coerce"
    )

    # 4. Validate review scores
    df["is_valid_review"] = (
        df["review_score"].between(1, 5)
    )

    # 5. Clean review text
    text_columns = [
        "review_comment_title",
        "review_comment_message"
    ]

    for column in text_columns:
        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
            .replace("", pd.NA)
        )

    # 6. Convert review timestamps
    date_columns = [
        "review_creation_date",
        "review_answer_timestamp"
    ]

    for column in date_columns:
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )

    # 7. Calculate response time in hours
    df["response_time_hours"] = (
        df["review_answer_timestamp"]
        - df["review_creation_date"]
    ).dt.total_seconds() / 3600

    return df.reset_index(drop=True)
