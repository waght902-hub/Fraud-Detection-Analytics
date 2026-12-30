WITH transaction_history AS (
    SELECT
        transaction_id,
        account_id,
        merchant_id,
        channel,
        transaction_timestamp,
        amount,
        COUNT(*) OVER (
            PARTITION BY account_id
            ORDER BY transaction_timestamp, transaction_id
            ROWS BETWEEN 10 PRECEDING AND 1 PRECEDING
        ) AS previous_txn_count,
        AVG(amount) OVER (
            PARTITION BY account_id
            ORDER BY transaction_timestamp, transaction_id
            ROWS BETWEEN 10 PRECEDING AND 1 PRECEDING
        ) AS previous_avg_amount,
        STDDEV_POP(amount) OVER (
            PARTITION BY account_id
            ORDER BY transaction_timestamp, transaction_id
            ROWS BETWEEN 10 PRECEDING AND 1 PRECEDING
        ) AS previous_std_amount
    FROM fraudguard.transactions
)
SELECT
    transaction_id,
    account_id,
    merchant_id,
    channel,
    transaction_timestamp,
    amount,
    ROUND(previous_avg_amount, 2) AS historical_average,
    ROUND(previous_avg_amount + 3 * previous_std_amount, 2) AS risk_threshold
FROM transaction_history
WHERE previous_txn_count >= 5
AND amount > previous_avg_amount + (3 * previous_std_amount)
ORDER BY amount DESC
LIMIT 100;