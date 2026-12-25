from sqlalchemy import text
from src.database import engine
from src.predict import predict_fraud, threshold


def process_transaction(transaction):

    # Arrange features in the exact model order
    model_input = [
        transaction["Time"],
        *[transaction[f"V{i}"] for i in range(1, 29)],
        transaction["Amount"]
    ]

    # Generate prediction
    probability, predicted_class = predict_fraud(model_input)

    # Prepare database values
    features = {
        f"V{i}": float(transaction[f"V{i}"])
        for i in range(1, 29)
    }

    transaction_query = text("""
        INSERT INTO transactions (
            transaction_amount,
            transaction_time,
            actual_class,
            V1, V2, V3, V4, V5, V6, V7, V8, V9, V10,
            V11, V12, V13, V14, V15, V16, V17, V18, V19,
            V20, V21, V22, V23, V24, V25, V26, V27, V28
        )
        VALUES (
            :amount, :transaction_time, NULL,
            :V1, :V2, :V3, :V4, :V5, :V6, :V7, :V8, :V9, :V10,
            :V11, :V12, :V13, :V14, :V15, :V16, :V17, :V18, :V19,
            :V20, :V21, :V22, :V23, :V24, :V25, :V26, :V27, :V28
        )
        RETURNING id
    """)

    prediction_query = text("""
        INSERT INTO predictions (
            transaction_id,
            fraud_probability,
            predicted_class,
            model_name,
            threshold_used
        )
        VALUES (
            :transaction_id,
            :probability,
            :predicted_class,
            :model_name,
            :threshold
        )
        RETURNING id
    """)

    values = {
        "amount": transaction["Amount"],
        "transaction_time": transaction["Time"],
        **features
    }

    # Insert both records atomically
    with engine.begin() as connection:

        transaction_id = connection.execute(
            transaction_query, values
        ).scalar()

        prediction_id = connection.execute(
            prediction_query,
            {
                "transaction_id": transaction_id,
                "probability": probability,
                "predicted_class": predicted_class,
                "model_name": "XGBoost",
                "threshold": threshold
            }
        ).scalar()

    return {
        "transaction_id": transaction_id,
        "prediction_id": prediction_id,
        "fraud_probability": probability,
        "predicted_class": predicted_class
    }
