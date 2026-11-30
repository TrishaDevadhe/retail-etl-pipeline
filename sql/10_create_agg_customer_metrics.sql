
DROP TABLE IF EXISTS agg_customer_metrics;

CREATE TABLE agg_customer_metrics AS

SELECT
    dc.customer_key,
    dc.customer_unique_id,
    dc.customer_city,
    dc.customer_state,

    COUNT(DISTINCT fs.order_id) AS total_orders,

    COUNT(*) AS total_items_purchased,

    SUM(fs.price) AS lifetime_product_revenue,

    SUM(fs.freight_value) AS lifetime_freight,

    SUM(fs.total_item_value) AS lifetime_sales_value,

    SUM(fs.total_item_value)
        / NULLIF(COUNT(DISTINCT fs.order_id), 0)
        AS average_order_value,

    MIN(fs.order_purchase_timestamp::DATE)
        AS first_purchase_date,

    MAX(fs.order_purchase_timestamp::DATE)
        AS last_purchase_date,

    CASE
        WHEN COUNT(DISTINCT fs.order_id) > 1
            THEN 'Repeat Customer'
        ELSE 'One-Time Customer'
    END AS customer_type

FROM fact_sales fs

INNER JOIN dim_customers dc
    ON fs.customer_key = dc.customer_key

GROUP BY
    dc.customer_key,
    dc.customer_unique_id,
    dc.customer_city,
    dc.customer_state;
