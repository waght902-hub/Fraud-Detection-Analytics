CREATE DATABASE IF NOT EXISTS fraudguard;
USE fraudguard;

CREATE TABLE IF NOT EXISTS accounts (
    account_id VARCHAR(20) PRIMARY KEY,
    account_type VARCHAR(30),
    opening_date DATE,
    region VARCHAR(60)
);

CREATE TABLE IF NOT EXISTS merchants (
    merchant_id VARCHAR(20) PRIMARY KEY,
    merchant_category VARCHAR(60),
    region VARCHAR(60)
);

CREATE TABLE IF NOT EXISTS transactions (
    transaction_id VARCHAR(20) PRIMARY KEY,
    account_id VARCHAR(20),
    transaction_timestamp DATETIME,
    amount DECIMAL(14,2),
    currency VARCHAR(5),
    merchant_id VARCHAR(20),
    channel VARCHAR(30),
    transaction_type VARCHAR(30),
    status VARCHAR(20),
    is_suspicious TINYINT(1),
    suspicion_reason VARCHAR(80),
    CONSTRAINT fk_transaction_account FOREIGN KEY (account_id) REFERENCES accounts(account_id),
    CONSTRAINT fk_transaction_merchant FOREIGN KEY (merchant_id) REFERENCES merchants(merchant_id),
    INDEX idx_transaction_timestamp (transaction_timestamp),
    INDEX idx_transaction_account_time (account_id, transaction_timestamp),
    INDEX idx_transaction_suspicious (is_suspicious)
);

CREATE TABLE IF NOT EXISTS investigation_outcomes (
    transaction_id VARCHAR(20) PRIMARY KEY,
    confirmed_suspicious TINYINT(1),
    review_outcome VARCHAR(40),
    review_date DATE,
    CONSTRAINT fk_outcome_transaction FOREIGN KEY (transaction_id) REFERENCES transactions(transaction_id)
);
