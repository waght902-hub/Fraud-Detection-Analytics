SELECT
    t.channel,
    m.merchant_category,
    COUNT(*) AS total_transactions,
    SUM(t.is_suspicious = 1) AS suspicious_transactions,
    ROUND(
        SUM(t.is_suspicious = 1) * 100.0 / COUNT(*), 2
    ) AS suspicious_rate,
    ROUND(SUM(t.amount), 2) AS total_transaction_value,
    SUM(io.confirmed_suspicious = 1) AS confirmed_suspicious
FROM fraudguard.transactions t
JOIN fraudguard.merchants m
    ON t.merchant_id = m.merchant_id
LEFT JOIN fraudguard.investigation_outcomes io
    ON t.transaction_id = io.transaction_id
GROUP BY t.channel, m.merchant_category
ORDER BY suspicious_rate DESC;