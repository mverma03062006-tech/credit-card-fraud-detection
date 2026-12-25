# Day 13 – Dockerization and Deployment

## 1. Objective

Containerize the Credit Card Fraud Detection System using Docker and Docker Compose.

The objective was to deploy the FastAPI backend and Streamlit frontend in separate containers while preserving the existing PostgreSQL database, trained models, and prediction threshold.

## 2. Environment

- OS: Ubuntu 26.04.1 LTS
- Architecture: Linux AMD64
- Python base image: python:3.14-slim
- Docker Engine: 29.10.2
- Docker Compose: 5.8.1
- PostgreSQL: Existing host installation
- Backend: FastAPI
- Frontend: Streamlit
- ML model: Tuned XGBoost classifier
- Fraud threshold: 0.6

## 3. Docker Configuration

Created the following files:

- Dockerfile.backend
- Dockerfile.frontend
- compose.yaml
- .dockerignore
- requirements-backend.txt
- requirements-frontend.txt

Separate dependency files were created for backend and frontend services. The original requirements.txt was preserved.

The backend image contains:
- FastAPI application
- Database integration
- Prediction pipeline
- Trained model artifacts
- Fraud threshold artifact

The frontend image contains:
- Streamlit application
- Frontend dependencies

## 4. Docker Networking and Database

Both containers use Linux host networking.

Service addresses:
- FastAPI: 127.0.0.1:8000
- Streamlit: 127.0.0.1:8501
- PostgreSQL: 127.0.0.1:5432

The existing PostgreSQL installation was reused. No database container was created, and no database migration or deletion was performed.

Database credentials are supplied to the backend through the Compose env_file configuration.

The .env file is excluded from Docker build contexts and is not copied into either image.

## 5. Docker Image Build

Both images built successfully.

| Image | Reported image size |
|---|---:|
| Backend | Approximately 1.36 GB |
| Frontend | Approximately 821 MB |

The images were built from python:3.14-slim.

Image-size optimization remains a future improvement.

## 6. Container Deployment

Both services started successfully using Docker Compose.

Container names:
- fraud-backend
- fraud-frontend

Both containers reported healthy status.

Health checks were configured for:
- FastAPI /health
- Streamlit /_stcore/health

## 7. API and Application Testing

### Backend API

GET / returned HTTP 200.

GET /health returned:

{
  "status": "healthy",
  "api": "healthy",
  "database": "healthy",
  "model": "healthy"
}

### Frontend

Streamlit dashboard loaded successfully in the browser.

The frontend health endpoint returned:
- HTTP 200
- Response: ok

A synthetic transaction was submitted through the dashboard, and a prediction result was displayed successfully.

## 8. Database Persistence Testing

Database records were inspected before and after Dockerized prediction testing.

| Metric | Before Docker testing | After testing |
|---|---:|---:|
| Transactions | 13 | 19 |
| Predictions | 12 | 18 |

The six additional transactions and six additional predictions were recorded during testing.

The latest prediction records were successfully retrieved through a SQL join.

The existing unmatched historical transaction remained unchanged.

## 9. Restart and Persistence Testing

Both application containers were restarted using:

docker compose restart

After restart:
- Backend remained healthy.
- Frontend remained healthy.
- PostgreSQL connection remained healthy.
- Model loading remained healthy.
- Transaction count remained 19.
- Prediction count remained 18.

This verified that restarting application containers did not affect existing PostgreSQL records.

## 10. Security and Build Context Verification

The .dockerignore file excludes:
- .env and .env.* files
- Virtual environments
- Git directory
- Raw datasets
- CSV files
- Jupyter notebooks
- Reports
- Python cache files
- Development configuration files

Container inspection confirmed that neither image contained:
- .env files
- CSV datasets
- Jupyter notebooks

The required application files and model artifacts were present.

## 11. Resource Usage

Observed container resource usage during inspection:

| Container | Memory usage |
|---|---:|
| Backend | Approximately 152 MiB |
| Frontend | Approximately 52 MiB |

These are point-in-time observations, not benchmark results.

## 12. Limitations and Future Improvements

- Deployment is currently local, not publicly hosted.
- Host networking is Linux-specific and intended for this local setup.
- The backend and frontend are bound to loopback addresses.
- Docker images are relatively large and should be optimized.
- All model artifacts are currently copied into the backend image.
- Production deployment would require appropriate networking, secret management, HTTPS, access control, and production database configuration.
- No public cloud deployment was performed.
- No model retraining or threshold modification was performed.

## 13. Final Outcome

Day 13 Dockerization and local deployment completed successfully.

Verified:
- Backend Docker image built.
- Frontend Docker image built.
- Both containers started successfully.
- API endpoints responded successfully.
- PostgreSQL connection worked from the backend.
- Trained model loaded successfully.
- Streamlit frontend communicated with the backend.
- Synthetic predictions were persisted in PostgreSQL.
- Database records survived container restarts.
- Sensitive files and raw datasets were excluded from the images.

Next: Day 14 – Final Project Review, Documentation, GitHub Preparation, and Project Completion.
