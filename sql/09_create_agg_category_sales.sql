
DROP TABLE IF EXISTS agg_category_sales;

CREATE TABLE agg_category_sales AS

SELECT
    COALESCE(
        dp.product_category_name_english,
        'Unknown'
    ) AS product_category,

    COUNT(*) AS total_items_sold,

    COUNT(DISTINCT fs.order_id) AS total_orders,

    COUNT(DISTINCT fs.customer_key) AS unique_customers,

    SUM(fs.price) AS gross_product_revenue,

    SUM(fs.freight_value) AS total_freight,

    SUM(fs.total_item_value) AS total_sales_value,

    AVG(fs.price) AS average_product_price

FROM fact_sales fs

LEFT JOIN dim_products dp
    ON fs.product_key = dp.product_key

GROUP BY
    COALESCE(
        dp.product_category_name_english,
        'Unknown'
    )

ORDER BY total_sales_value DESC;
