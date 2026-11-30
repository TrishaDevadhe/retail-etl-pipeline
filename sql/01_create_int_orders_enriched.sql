
DROP TABLE IF EXISTS int_orders_enriched;

CREATE TABLE int_orders_enriched AS

WITH payment_summary AS (
    SELECT
        order_id,
        SUM(payment_value) AS total_payment,
        COUNT(*) AS payment_count,
        COUNT(DISTINCT payment_type) AS payment_type_count,
        STRING_AGG(DISTINCT payment_type, ', ') AS payment_methods
    FROM stg_payments
    WHERE is_valid_payment = TRUE
    GROUP BY order_id
),

review_summary AS (
    SELECT
        order_id,
        AVG(review_score) AS average_review_score,
        COUNT(*) AS review_count,
        AVG(response_time_hours) AS average_response_hours
    FROM stg_reviews
    WHERE is_valid_review = TRUE
    GROUP BY order_id
)

SELECT
    o.order_id,
    o.customer_id,
    c.customer_unique_id,
    c.customer_city,
    c.customer_state,

    o.order_status,
    o.order_purchase_timestamp,
    o.order_approved_at,
    o.order_delivered_carrier_date,
    o.order_delivered_customer_date,
    o.order_estimated_delivery_date,

    o.delivery_days,
    o.delivery_delay_days,
    o.delivery_performance,

    COALESCE(p.total_payment, 0) AS total_payment,
    COALESCE(p.payment_count, 0) AS payment_count,
    COALESCE(p.payment_type_count, 0) AS payment_type_count,
    p.payment_methods,

    r.average_review_score,
    COALESCE(r.review_count, 0) AS review_count,
    r.average_response_hours

FROM stg_orders o

LEFT JOIN stg_customers c
    ON o.customer_id = c.customer_id

LEFT JOIN payment_summary p
    ON o.order_id = p.order_id

LEFT JOIN review_summary r
    ON o.order_id = r.order_id;
