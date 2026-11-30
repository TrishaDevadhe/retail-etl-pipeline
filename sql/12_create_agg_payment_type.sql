DROP TABLE IF EXISTS agg_payment_type;

CREATE TABLE agg_payment_type AS
SELECT
    payment_type,
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(payment_value) AS total_payment_value,
    AVG(payment_value) AS average_payment_value,
    AVG(payment_installments) AS average_installments,
    MAX(payment_installments) AS maximum_installments,
    COUNT(*) FILTER (
        WHERE payment_installments > 1
    ) AS installment_transactions
FROM stg_payments
WHERE is_valid_payment = TRUE
GROUP BY payment_type
ORDER BY total_payment_value DESC;