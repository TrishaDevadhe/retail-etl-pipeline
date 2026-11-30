DROP TABLE IF EXISTS dim_date;

CREATE TABLE dim_date AS
WITH date_series AS (
    SELECT
        generate_series(
            DATE '2016-01-01',
            DATE '2018-12-31',
            INTERVAL '1 day'
        )::DATE AS date
)
SELECT
    TO_CHAR(date, 'YYYYMMDD')::INTEGER AS date_key,
    date AS full_date,
    EXTRACT(YEAR FROM date)::INTEGER AS year,
    EXTRACT(QUARTER FROM date)::INTEGER AS quarter,
    EXTRACT(MONTH FROM date)::INTEGER AS month,
    TO_CHAR(date, 'Month') AS month_name,
    EXTRACT(WEEK FROM date)::INTEGER AS week_number,
    EXTRACT(DAY FROM date)::INTEGER AS day,
    TO_CHAR(date, 'Day') AS day_name,
    CASE
        WHEN EXTRACT(ISODOW FROM date) IN (6, 7) THEN TRUE
        ELSE FALSE
    END AS is_weekend
FROM date_series;