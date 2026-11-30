DROP TABLE IF EXISTS agg_shipment_metrics;

CREATE TABLE agg_shipment_metrics AS
SELECT
    COUNT(*) AS total_orders,

    COUNT(*) FILTER (
        WHERE delivery_performance = 'on_time'
    ) AS on_time_orders,

    COUNT(*) FILTER (
        WHERE delivery_performance = 'delayed'
    ) AS delayed_orders,

    COUNT(*) FILTER (
        WHERE delivery_performance = 'not_delivered'
    ) AS not_delivered_orders,

    ROUND(AVG(delivery_days)::NUMERIC, 2)
        AS average_delivery_days,

    ROUND(AVG(delivery_delay_days)::NUMERIC, 2)
        AS average_delivery_delay_days,

    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE delivery_performance = 'on_time'
        ) / NULLIF(
            COUNT(*) FILTER (
                WHERE delivery_performance IN ('on_time', 'delayed')
            ), 0
        ),
        2
    ) AS on_time_delivery_percentage

FROM int_orders_enriched;