DROP TABLE IF EXISTS agg_delivery_status;

CREATE TABLE agg_delivery_status AS
SELECT
    delivery_performance AS delivery_status,

    COUNT(*) AS total_orders,

    ROUND(
        AVG(delivery_days)::NUMERIC,
        2
    ) AS average_delivery_days,

    ROUND(
        AVG(delivery_delay_days)::NUMERIC,
        2
    ) AS average_delivery_delay_days,

    ROUND(
        100.0 * COUNT(*) /
        NULLIF(SUM(COUNT(*)) OVER (), 0),
        2
    ) AS percentage_of_orders

FROM int_orders_enriched
GROUP BY delivery_performance
ORDER BY total_orders DESC;