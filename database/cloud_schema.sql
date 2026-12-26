-- Cloud PostgreSQL schema
-- Creates an empty database structure; does not copy local records.

CREATE TABLE IF NOT EXISTS transactions (
    id BIGSERIAL PRIMARY KEY,
    transaction_amount NUMERIC(12, 2) NOT NULL,
    transaction_time NUMERIC,
    actual_class SMALLINT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    V1 DOUBLE PRECISION,
    V2 DOUBLE PRECISION,
    V3 DOUBLE PRECISION,
    V4 DOUBLE PRECISION,
    V5 DOUBLE PRECISION,
    V6 DOUBLE PRECISION,
    V7 DOUBLE PRECISION,
    V8 DOUBLE PRECISION,
    V9 DOUBLE PRECISION,
    V10 DOUBLE PRECISION,
    V11 DOUBLE PRECISION,
    V12 DOUBLE PRECISION,
    V13 DOUBLE PRECISION,
    V14 DOUBLE PRECISION,
    V15 DOUBLE PRECISION,
    V16 DOUBLE PRECISION,
    V17 DOUBLE PRECISION,
    V18 DOUBLE PRECISION,
    V19 DOUBLE PRECISION,
    V20 DOUBLE PRECISION,
    V21 DOUBLE PRECISION,
    V22 DOUBLE PRECISION,
    V23 DOUBLE PRECISION,
    V24 DOUBLE PRECISION,
    V25 DOUBLE PRECISION,
    V26 DOUBLE PRECISION,
    V27 DOUBLE PRECISION,
    V28 DOUBLE PRECISION,
    CONSTRAINT transactions_actual_class_check
        CHECK (actual_class IN (0, 1))
);

CREATE TABLE IF NOT EXISTS predictions (
    id BIGSERIAL PRIMARY KEY,
    transaction_id BIGINT NOT NULL,
    fraud_probability DOUBLE PRECISION NOT NULL,
    predicted_class SMALLINT NOT NULL,
    model_name VARCHAR(100) NOT NULL,
    threshold_used DOUBLE PRECISION NOT NULL,
    predicted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_transaction
        FOREIGN KEY (transaction_id)
        REFERENCES transactions(id)
        ON DELETE CASCADE,

    CONSTRAINT predictions_fraud_probability_check
        CHECK (fraud_probability >= 0 AND fraud_probability <= 1),

    CONSTRAINT predictions_predicted_class_check
        CHECK (predicted_class IN (0, 1)),

    CONSTRAINT predictions_threshold_used_check
        CHECK (threshold_used >= 0 AND threshold_used <= 1)
);
