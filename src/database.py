import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

load_dotenv()

database_url = os.getenv("DATABASE_URL")

if database_url:
    if database_url.startswith("postgres://"):
        database_url = database_url.replace(
            "postgres://", "postgresql://", 1
        )

    from sqlalchemy.engine import make_url
    url = make_url(database_url).set(
        drivername="postgresql+psycopg"
    )
else:
    url = URL.create(
        drivername="postgresql+psycopg",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        database=os.getenv("DB_NAME")
    )

engine = create_engine(url, pool_pre_ping=True)

def test_connection():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return result.scalar() == 1
def insert_transaction(amount, transaction_time, actual_class, features):
    query = text("""
        INSERT INTO transactions (
            transaction_amount,
            transaction_time,
            actual_class,
            V1, V2, V3, V4, V5, V6, V7, V8, V9, V10,
            V11, V12, V13, V14, V15, V16, V17, V18, V19,
            V20, V21, V22, V23, V24, V25, V26, V27, V28
        )
        VALUES (
            :amount, :transaction_time, :actual_class,
            :V1, :V2, :V3, :V4, :V5, :V6, :V7, :V8, :V9, :V10,
            :V11, :V12, :V13, :V14, :V15, :V16, :V17, :V18, :V19,
            :V20, :V21, :V22, :V23, :V24, :V25, :V26, :V27, :V28
        )
        RETURNING id
    """)

    values = {
        "amount": amount,
        "transaction_time": transaction_time,
        "actual_class": actual_class,
        **{f"V{i}": float(features[f"V{i}"]) for i in range(1, 29)}
    }

    with engine.begin() as connection:
        result = connection.execute(query, values)
        return result.scalar()
def insert_prediction(transaction_id, fraud_probability, predicted_class,
                      model_name, threshold_used):

    query = text("""
        INSERT INTO predictions (
            transaction_id,
            fraud_probability,
            predicted_class,
            model_name,
            threshold_used
        )
        VALUES (
            :transaction_id,
            :fraud_probability,
            :predicted_class,
            :model_name,
            :threshold_used
        )
        RETURNING id
    """)

    values = {
        "transaction_id": transaction_id,
        "fraud_probability": fraud_probability,
        "predicted_class": predicted_class,
        "model_name": model_name,
        "threshold_used": threshold_used
    }

    with engine.begin() as connection:
        result = connection.execute(query, values)
        return result.scalar()
