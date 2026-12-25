import joblib
import pandas as pd

MODEL_PATH = "models/tuned_xgboost.pkl"
THRESHOLD_PATH = "models/fraud_threshold.pkl"

model = joblib.load(MODEL_PATH)
threshold = joblib.load(THRESHOLD_PATH)

FEATURE_COLUMNS = [
    "Time",
    *[f"V{i}" for i in range(1, 29)],
    "Amount"
]


def predict_fraud(transaction):
    input_data = pd.DataFrame(
        [transaction],
        columns=FEATURE_COLUMNS
    )

    probability = float(model.predict_proba(input_data)[0][1])
    predicted_class = int(probability >= threshold)

    return probability, predicted_class
