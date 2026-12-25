# Day 12 – Integration and End-to-End Testing

## 1. Overview

Tested the integration of:
- Streamlit frontend
- FastAPI backend
- Tuned XGBoost model
- PostgreSQL database

Selected model: Tuned XGBoost
Decision threshold: 0.60
Input features: Time, V1–V28, Amount

## 2. API Testing

| Test | Expected Result | Actual Result |
|---|---|---|
| GET / | HTTP 200 | PASS |
| GET /health | HTTP 200, healthy | PASS |
| Valid POST /predict | HTTP 200 | PASS |
| Missing V28 | HTTP 422 | PASS |
| Extra Class field | HTTP 422 | PASS |
| String Amount | HTTP 422 | PASS |
| NaN / Infinity | HTTP 422 | PASS |
| Negative Amount | HTTP 422 | PASS |
| Negative Time | HTTP 422 | PASS |
| Zero boundary values | HTTP 200 | PASS |
| Malformed JSON | HTTP 422 | PASS |
| Empty JSON | HTTP 422 | PASS |
| GET /predict | HTTP 405 | PASS |

## 3. Validation Improvements

Updated src/api.py:
- Time must be non-negative.
- Amount must be non-negative.
- Strict float validation retained.
- Extra fields rejected.
- NaN and Infinity rejected.

Updated app.py:
- Added min_value=0.0 to Transaction Time input.
- Amount already enforced min_value=0.0.

Frontend and backend validation are now consistent.

## 4. Database Integration

Verified:
- Transactions and predictions are linked by transaction_id.
- Both inserts execute within one database transaction.
- Failed prediction insertion rolls back the transaction insertion.

Atomicity test:
- Transactions before: 10
- Temporary transaction ID: 11
- Prediction insertion: Rejected
- Transactions after: 10
- Rollback successful: True

## 5. Threshold Verification

Decision threshold: 0.60

Classification rule:
- Probability >= 0.60: Fraud (1)
- Probability < 0.60: Legitimate (0)

Stored prediction comparison:
- Predictions checked: 9
- Threshold mismatches: 0
- Threshold logic correct: True

The selected model and threshold were not modified.

## 6. Repeated Prediction Testing

Submitted the same input twice.

| Attempt | Transaction ID | Prediction ID | HTTP |
|---|---:|---:|---:|
| 1 | 12 | 11 | 200 |
| 2 | 13 | 12 | 200 |

Both requests produced the same probability:
0.000501188391353935

Verified that each request creates a distinct transaction and prediction.

## 7. Frontend End-to-End Testing

Submitted a transaction through Streamlit.

Input:
- Time: 500
- Amount: 250
- V1–V28: 0

Result:
- Prediction: Legitimate
- Fraud probability: 0.000501188391353935
- Displayed probability: 0.0501%
- Threshold: 0.60
- Model: XGBoost
- Transaction ID: 14
- Prediction ID: 13

Verified that the same transaction and prediction values
were correctly persisted in PostgreSQL.

## 8. Final Database State

Final verification:
- Transactions: 13
- Predictions: 12
- Unmatched transactions: 1
- Orphan predictions: 0

Historical observations:
- Transaction ID 1 is a pre-existing unmatched transaction.
- Transactions 8 and 9 contain negative values from tests
  performed before the API validation fixes.
- These historical records were preserved.

## 9. Python Syntax Verification

Command:
python -m compileall -q app.py src

Result: Passed with no syntax errors.

## 10. Conclusion

Core Day 12 integration tests passed.

Verified:
- API functionality and validation
- Frontend/backend communication
- Model inference
- Database persistence
- Database transaction rollback
- Repeated prediction handling
- Threshold classification
- End-to-end prediction workflow

No model retraining or threshold modification was performed.

Known historical database exceptions are documented above.

Next: Day 13 – Dockerization and Deployment.
