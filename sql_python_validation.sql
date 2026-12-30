WITH sql_metrics AS (
    SELECT
        COUNT(*) AS total_transactions,
        SUM(is_suspicious = 1) AS suspicious_transactions
    FROM fraudguard.transactions
)
SELECT
    total_transactions AS sql_total,
    100000 AS python_total,
    CASE
        WHEN total_transactions = 100000 THEN 'MATCH'
        ELSE 'MISMATCH'
    END AS total_validation,
    suspicious_transactions AS sql_suspicious,
    1200 AS python_suspicious,
    CASE
        WHEN suspicious_transactions = 1200 THEN 'MATCH'
        ELSE 'MISMATCH'
    END AS suspicious_validation
FROM sql_metrics;