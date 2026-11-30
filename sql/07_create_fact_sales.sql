DROP TABLE IF EXISTS fact_sales;

CREATE TABLE fact_sales AS
SELECT
    oi.order_id,
    oi.order_item_id,

    dc.customer_key,
    dp.product_key,
    ds.seller_key,
    dd.date_key,

    oi.price,
    oi.freight_value,
    oi.total_item_value,

    o.order_status,
    o.order_purchase_timestamp,
    o.order_delivered_customer_date,
    o.delivery_days,
    o.delivery_delay_days,
    o.delivery_performance

FROM int_order_items_enriched oi

LEFT JOIN dim_customers dc
    ON oi.customer_unique_id = dc.customer_unique_id

LEFT JOIN dim_products dp
    ON oi.product_id = dp.product_id

LEFT JOIN dim_sellers ds
    ON oi.seller_id = ds.seller_id

LEFT JOIN dim_date dd
    ON oi.order_purchase_timestamp::DATE = dd.full_date

LEFT JOIN int_orders_enriched o
    ON oi.order_id = o.order_id;