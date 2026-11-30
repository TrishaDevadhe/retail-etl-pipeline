
import pandas as pd

from src.transformation.transform_products import transform_products


def test_product_transformation():

    products = pd.DataFrame([
        {
            "product_id": " ABC123 ",
            "product_category_name": " beleza_saude ",
            "product_name_lenght": "45",
            "product_description_lenght": "200",
            "product_photos_qty": "3",
            "product_weight_g": "500",
            "product_length_cm": "20",
            "product_height_cm": "10",
            "product_width_cm": "15"
        }
    ])

    translations = pd.DataFrame([
        {
            "product_category_name": "beleza_saude",
            "product_category_name_english": "health_beauty"
        }
    ])

    result = transform_products(products, translations)

    assert result.iloc[0]["product_id"] == "abc123"
    assert result.iloc[0]["product_category_name_english"] == "health_beauty"
    assert result.iloc[0]["product_weight_g"] == 500
    assert result.iloc[0]["product_photos_qty"] == 3


def test_missing_translation_uses_original_category():

    products = pd.DataFrame([
        {
            "product_id": "P001",
            "product_category_name": "unknown_category",
            "product_name_lenght": "20",
            "product_description_lenght": "100",
            "product_photos_qty": "2",
            "product_weight_g": "300",
            "product_length_cm": "10",
            "product_height_cm": "10",
            "product_width_cm": "10"
        }
    ])

    translations = pd.DataFrame(columns=[
        "product_category_name",
        "product_category_name_english"
    ])

    result = transform_products(products, translations)

    assert result.iloc[0]["product_category_name_english"] == "unknown_category"
