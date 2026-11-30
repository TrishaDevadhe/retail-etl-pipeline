
DROP TABLE IF EXISTS int_order_items_enriched;

CREATE TABLE int_order_items_enriched AS

SELECT
    oi.order_id,
    oi.order_item_id,
    oi.product_id,
    oi.seller_id,

    oi.shipping_limit_date,
    oi.price,
    oi.freight_value,
    oi.total_item_value,
    oi.is_valid_record,

    p.product_category_name,
    p.product_category_name_english,
    p.product_weight_g,
    p.product_length_cm,
    p.product_height_cm,
    p.product_width_cm,

    s.seller_city,
    s.seller_state,

    o.customer_id,
    o.customer_unique_id,
    o.customer_city,
    o.customer_state,

    o.order_status,
    o.order_purchase_timestamp,
    o.order_delivered_customer_date,
    o.delivery_days,
    o.delivery_delay_days,
    o.delivery_performance

FROM stg_order_items oi

LEFT JOIN stg_products p
    ON oi.product_id = p.product_id

LEFT JOIN stg_sellers s
    ON oi.seller_id = s.seller_id

LEFT JOIN int_orders_enriched o
    ON oi.order_id = o.order_id;
