WITH account_frequency AS (
    SELECT
        account_id,
        COUNT(*) AS total_transactions,
        SUM(amount) AS total_amount,
        AVG(amount) AS average_amount
    FROM fraudguard.transactions
    GROUP BY account_id
),
frequency_stats AS (
    SELECT
        AVG(total_transactions) AS avg_frequency,
        STDDEV_POP(total_transactions) AS std_frequency
    FROM account_frequency
)
SELECT
    af.account_id,
    a.account_type,
    a.region,
    af.total_transactions,
    ROUND(af.total_amount, 2) AS total_amount,
    ROUND(af.average_amount, 2) AS average_amount
FROM account_frequency af
JOIN fraudguard.accounts a
    ON af.account_id = a.account_id
CROSS JOIN frequency_stats fs
WHERE af.total_transactions > fs.avg_frequency + (2 * fs.std_frequency)
ORDER BY af.total_transactions DESC;