WITH daily_volume AS (
    SELECT
        DATE(transaction_timestamp) AS transaction_date,
        COUNT(*) AS total_transactions,
        SUM(amount) AS total_value,
        SUM(is_suspicious = 1) AS suspicious_transactions
    FROM fraudguard.transactions
    GROUP BY DATE(transaction_timestamp)
),
rolling_stats AS (
    SELECT
        *,
        COUNT(*) OVER (
            ORDER BY transaction_date
            ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING
        ) AS previous_days,
        AVG(total_transactions) OVER (
            ORDER BY transaction_date
            ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING
        ) AS avg_previous_7,
        STDDEV_POP(total_transactions) OVER (
            ORDER BY transaction_date
            ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING
        ) AS std_previous_7
    FROM daily_volume
)
SELECT
    transaction_date,
    total_transactions,
    suspicious_transactions,
    ROUND(total_value, 2) AS total_value,
    ROUND(avg_previous_7, 2) AS previous_average
FROM rolling_stats
WHERE previous_days = 7
AND total_transactions > avg_previous_7 + (2 * std_previous_7)
ORDER BY total_transactions DESC;