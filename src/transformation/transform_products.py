
import pandas as pd


def transform_products(
    products: pd.DataFrame,
    category_translation: pd.DataFrame
) -> pd.DataFrame:
    """
    Clean product data and translate Portuguese categories
    into English.
    """

    df = products.copy()
    translations = category_translation.copy()

    # 1. Remove duplicate product records
    df = df.drop_duplicates(subset=["product_id"])

    # 2. Standardize product IDs
    df["product_id"] = (
        df["product_id"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    # 3. Standardize product category names
    df["product_category_name"] = (
        df["product_category_name"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    translations["product_category_name"] = (
        translations["product_category_name"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    # 4. Remove duplicate translation keys
    translations = translations.drop_duplicates(
        subset=["product_category_name"]
    )

    # 5. Join English category translations
    df = df.merge(
        translations,
        on="product_category_name",
        how="left",
        validate="many_to_one"
    )

    # 6. Keep original category when translation is unavailable
    df["product_category_name_english"] = (
        df["product_category_name_english"]
        .fillna(df["product_category_name"])
    )

    # 7. Convert product measurements into numeric values
    numeric_columns = [
        "product_name_lenght",
        "product_description_lenght",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    return df.reset_index(drop=True)
