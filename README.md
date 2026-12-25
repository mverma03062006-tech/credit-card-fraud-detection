# Credit Card Fraud Detection System

An end-to-end machine learning application for detecting potentially fraudulent credit card transactions using a tuned XGBoost classifier.

The system integrates a Streamlit dashboard, FastAPI backend, PostgreSQL database, and Docker-based local deployment.

## Features

- Credit card fraud classification using XGBoost.
- Fraud probability scoring with a saved decision threshold.
- Interactive Streamlit dashboard.
- FastAPI prediction service with strict input validation.
- PostgreSQL transaction and prediction persistence.
- Atomic database operations and rollback handling.
- Hyperparameter tuning and threshold evaluation.
- Model calibration comparison and SHAP feature importance.
- Separate Docker containers for frontend and backend.

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python |
| Machine Learning | XGBoost, Scikit-learn |
| Data Processing | Pandas, NumPy |
| Model Interpretation | SHAP |
| Backend | FastAPI |
| Frontend | Streamlit |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Deployment | Docker, Docker Compose |

## Machine Learning

**Selected model:** Tuned XGBoost classifier

**Input features:** 30 (`Time`, `V1`–`V28`, `Amount`)

**Saved decision threshold:** 0.60

Classification rule:

- Probability >= 0.60: Fraud (1)
- Probability < 0.60: Legitimate (0)

### Held-out Test Results

| Metric | Threshold 0.60 |
|---|---:|
| Precision | 87.10% |
| Recall | 82.65% |
| F1-score | 84.82% |

The hyperparameter tuning comparison recorded a mean cross-validation ROC-AUC of approximately 0.9828 and mean PR-AUC of approximately 0.8377 for its top listed XGBoost configuration. These are cross-validation tuning results, not held-out test metrics.

### Model Interpretability

SHAP analysis ranked `V14` as the highest feature by mean absolute SHAP value, followed by `V4` and `V12`.


## System Architecture

1. The user enters transaction details through the Streamlit dashboard.
2. Streamlit sends the transaction data to the FastAPI backend.
3. FastAPI validates the input and passes the 30 features to the prediction pipeline.
4. The saved XGBoost model generates a fraud probability.
5. The saved 0.60 threshold determines the predicted class.
6. SQLAlchemy stores the transaction and prediction in PostgreSQL within an atomic database transaction.
7. The API returns the prediction details to the dashboard.

## Project Structure

- `app.py` - Streamlit frontend.
- `src/api.py` - FastAPI application and endpoints.
- `src/predict.py` - Model loading and prediction logic.
- `src/pipeline.py` - End-to-end prediction and database workflow.
- `src/database.py` - PostgreSQL connection and configuration.
- `models/tuned_xgboost.pkl` - Selected trained model.
- `models/fraud_threshold.pkl` - Saved classification threshold.
- `reports/` - Project evaluation and deployment reports.
- `requirements.txt` - Development dependencies.
- `requirements-backend.txt` - Backend dependencies.
- `requirements-frontend.txt` - Frontend dependencies.
- `Dockerfile.backend` - Backend image configuration.
- `Dockerfile.frontend` - Frontend image configuration.
- `compose.yaml` - Docker Compose configuration.
- `.dockerignore` - Files excluded from Docker build context.
- `.gitignore` - Files excluded from Git.


## Local Setup

### Prerequisites

- Python 3.14
- PostgreSQL
- Git

### Installation

1. Clone or download the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Create a `.env` file in the project root.
5. Configure the following database variables in `.env`:

   - `DB_HOST`
   - `DB_NAME`
   - `DB_PASSWORD`
   - `DB_PORT`
   - `DB_USER`

6. Ensure PostgreSQL is running and the configured database is available.
7. Start the backend using `uvicorn src.api:app --host 127.0.0.1 --port 8000`.
8. Start the frontend using `streamlit run app.py`.

### Local URLs

- Streamlit dashboard: http://127.0.0.1:8501
- FastAPI service: http://127.0.0.1:8000
- Interactive API documentation: http://127.0.0.1:8000/docs
- Backend health check: http://127.0.0.1:8000/health

## Docker Deployment

The project uses separate Docker containers for the FastAPI backend and Streamlit frontend.

Build and start both services with `sudo docker compose -f compose.yaml up -d --build`.

Check container status with `sudo docker compose -f compose.yaml ps`.

View service logs with `sudo docker compose -f compose.yaml logs`.

Stop the services with `sudo docker compose -f compose.yaml down`.

The current deployment uses Linux host networking and an existing PostgreSQL instance on the host machine.


## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Backend welcome/status |
| GET | `/health` | Backend, database, and model health |
| POST | `/predict` | Predict whether a transaction is fraudulent |
| GET | `/docs` | Interactive API documentation |

The prediction endpoint accepts the 30 transaction features and returns the prediction probability, predicted class, threshold, and database record identifiers.

## Testing and Validation

The project includes:

- Input validation tests for the prediction API.
- Model inference and threshold classification checks.
- Database persistence verification.
- Transaction rollback testing.
- Repeated prediction handling.
- End-to-end API and dashboard testing.
- Docker container health checks.

The final deployment verification confirmed healthy backend and frontend services. The backend health endpoint returned healthy status for the API, database, and model.

## Security and Data Handling

- Database credentials are stored in a local `.env` file.
- `.env` files are excluded from Git and Docker build contexts.
- Dataset files and experimental artifacts are excluded from Git.
- API inputs are validated before prediction.
- Database transaction and prediction inserts use an atomic transaction.
- No database records are deleted as part of deployment verification.

Do not publish database credentials, private datasets, or other sensitive files.

## Known Limitations

- The current deployment is intended for local use.
- Docker services use Linux host networking.
- Both application services bind to loopback addresses.
- The existing PostgreSQL instance runs outside Docker.
- Docker images are relatively large.
- Production deployment would require additional network, authentication, HTTPS, and secrets-management configuration.

## Future Improvements

- Deploy the application to a cloud platform.
- Add authentication and role-based access.
- Introduce production-grade secrets management.
- Optimize Docker image sizes.
- Add automated CI/CD and monitoring.

## Project Status

The model training, evaluation, prediction pipeline, database integration, Streamlit interface, API, integration tests, and local Docker deployment have been completed.

The selected model and saved classification threshold remain unchanged during deployment and final verification.
