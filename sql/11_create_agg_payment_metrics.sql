DROP TABLE IF EXISTS agg_payment_metrics;

CREATE TABLE agg_payment_metrics AS
SELECT
    COUNT(*) AS total_payment_transactions,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(payment_value) AS total_payment_value,
    AVG(payment_value) AS average_payment_value,
    MIN(payment_value) AS minimum_payment_value,
    MAX(payment_value) AS maximum_payment_value,
    AVG(payment_installments) AS average_installments,
    MAX(payment_installments) AS maximum_installments,
    COUNT(*) FILTER (
        WHERE payment_installments > 1
    ) AS installment_transactions,
    COUNT(*) FILTER (
        WHERE payment_installments = 1
    ) AS single_payment_transactions
FROM stg_payments
WHERE is_valid_payment = TRUE;