USE fraudguard;

-- 1. Transaction volume and value by day
SELECT DATE(transaction_timestamp) AS transaction_date,
       COUNT(*) AS transaction_count,
       SUM(amount) AS total_value
FROM transactions
GROUP BY DATE(transaction_timestamp)
ORDER BY transaction_date;

-- 2. Flagged transaction rate by payment channel
SELECT channel,
       COUNT(*) AS total_transactions,
       SUM(is_suspicious) AS flagged_transactions,
       ROUND(100.0 * SUM(is_suspicious) / COUNT(*), 2) AS flagged_rate_pct
FROM transactions
GROUP BY channel
ORDER BY flagged_rate_pct DESC;

-- 3. Accounts with the highest transaction frequency
SELECT account_id, COUNT(*) AS transaction_count, SUM(amount) AS total_value
FROM transactions
GROUP BY account_id
ORDER BY transaction_count DESC
LIMIT 20;

-- 4. Repeated high-value activity within a calendar day
SELECT account_id, DATE(transaction_timestamp) AS activity_date,
       COUNT(*) AS transaction_count, SUM(amount) AS total_value
FROM transactions
WHERE amount >= 5000
GROUP BY account_id, DATE(transaction_timestamp)
HAVING COUNT(*) >= 3
ORDER BY transaction_count DESC, total_value DESC;

-- 5. Investigation outcome summary
SELECT review_outcome, COUNT(*) AS reviewed_transactions,
       SUM(confirmed_suspicious) AS confirmed_suspicious
FROM investigation_outcomes
GROUP BY review_outcome
ORDER BY reviewed_transactions DESC;

-- 6. Flagged transaction details with account and merchant context
SELECT t.transaction_id, t.account_id, a.account_type, a.region AS account_region,
       t.amount, t.channel, t.transaction_timestamp,
       m.merchant_category, m.region AS merchant_region, t.suspicion_reason
FROM transactions t
LEFT JOIN accounts a ON t.account_id = a.account_id
LEFT JOIN merchants m ON t.merchant_id = m.merchant_id
WHERE t.is_suspicious = 1
ORDER BY t.amount DESC;
