
import pandas as pd


def transform_geolocation(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    # 1. Standardize postal code
    df["geolocation_zip_code_prefix"] = (
        df["geolocation_zip_code_prefix"]
        .astype("string")
        .str.strip()
        .str.zfill(5)
    )

    # 2. Convert coordinates to numeric
    coordinate_columns = [
        "geolocation_lat",
        "geolocation_lng"
    ]

    for column in coordinate_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # 3. Standardize city names
    df["geolocation_city"] = (
        df["geolocation_city"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    # 4. Standardize state codes
    df["geolocation_state"] = (
        df["geolocation_state"]
        .astype("string")
        .str.strip()
        .str.upper()
    )

    # 5. Validate coordinate ranges
    df["is_valid_coordinate"] = (
        df["geolocation_lat"].between(-90, 90)
        & df["geolocation_lng"].between(-180, 180)
    )

    # 6. Remove exact duplicate records
    df = df.drop_duplicates()

    return df.reset_index(drop=True)
