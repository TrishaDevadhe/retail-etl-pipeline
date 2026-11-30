
DROP TABLE IF EXISTS dim_customers;

CREATE TABLE dim_customers AS

WITH customer_base AS (
    SELECT DISTINCT
        customer_unique_id,
        customer_id,
        customer_city,
        customer_state,
        customer_zip_code_prefix
    FROM stg_customers
),

account_counts AS (
    SELECT
        customer_unique_id,
        COUNT(DISTINCT customer_id) AS customer_account_count
    FROM customer_base
    GROUP BY customer_unique_id
),

ranked_customers AS (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY customer_unique_id
            ORDER BY customer_id
        ) AS row_num
    FROM customer_base
)

SELECT
    ROW_NUMBER() OVER (
        ORDER BY r.customer_unique_id
    ) AS customer_key,

    r.customer_unique_id,
    r.customer_city,
    r.customer_state,
    r.customer_zip_code_prefix,
    a.customer_account_count

FROM ranked_customers r

JOIN account_counts a
    ON r.customer_unique_id = a.customer_unique_id

WHERE r.row_num = 1;
