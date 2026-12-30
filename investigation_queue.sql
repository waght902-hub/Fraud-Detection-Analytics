SELECT
    t.transaction_id,
    t.account_id,
    a.account_type,
    a.region AS account_region,
    t.amount,
    t.transaction_timestamp,
    t.channel,
    t.transaction_type,
    m.merchant_category,
    CASE
        WHEN io.confirmed_suspicious = 1 THEN 'Confirmed Suspicious'
        WHEN io.confirmed_suspicious = 0 THEN 'Not Confirmed'
        ELSE 'Pending Review'
    END AS investigation_status,
    io.review_outcome,
    io.review_date
FROM fraudguard.transactions t
JOIN fraudguard.accounts a
    ON t.account_id = a.account_id
JOIN fraudguard.merchants m
    ON t.merchant_id = m.merchant_id
LEFT JOIN fraudguard.investigation_outcomes io
    ON t.transaction_id = io.transaction_id
WHERE t.is_suspicious = 1
   OR io.confirmed_suspicious = 1
ORDER BY t.amount DESC
LIMIT 100;-