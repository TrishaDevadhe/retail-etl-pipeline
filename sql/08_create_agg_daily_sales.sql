
DROP TABLE IF EXISTS agg_daily_sales;

CREATE TABLE agg_daily_sales AS

SELECT
    order_purchase_timestamp::DATE AS sales_date,

    COUNT(DISTINCT order_id) AS total_orders,

    COUNT(*) AS total_items_sold,

    COUNT(DISTINCT customer_key) AS unique_customers,

    SUM(price) AS gross_product_revenue,

    SUM(freight_value) AS total_freight,

    SUM(total_item_value) AS total_sales_value,

    AVG(total_item_value) AS average_item_value,

    SUM(total_item_value)
        / NULLIF(COUNT(DISTINCT order_id), 0)
        AS average_order_value

FROM fact_sales

WHERE order_purchase_timestamp IS NOT NULL

GROUP BY order_purchase_timestamp::DATE

ORDER BY sales_date;
