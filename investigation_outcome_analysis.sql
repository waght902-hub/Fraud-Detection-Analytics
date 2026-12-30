SELECT
    COUNT(*) AS total_transactions,
    SUM(t.is_suspicious = 1) AS suspicious_transactions,
    COUNT(io.transaction_id) AS reviewed_transactions,
    SUM(io.confirmed_suspicious = 1) AS confirmed_suspicious,
    SUM(io.confirmed_suspicious = 0) AS not_confirmed,
    SUM(io.transaction_id IS NULL) AS unreviewed_transactions
FROM fraudguard.transactions t
LEFT JOIN fraudguard.investigation_outcomes io
    ON t.transaction_id = io.transaction_id;