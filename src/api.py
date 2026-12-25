from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field
from src.database import test_connection

try:
    from src.predict import model, threshold
    MODEL_AVAILABLE = True
except Exception:
    model = None
    threshold = None
    MODEL_AVAILABLE = False

app = FastAPI(
    title="Credit Card Fraud Detection API",
    description="REST API for detecting fraudulent credit card transactions using XGBoost.",
    version="1.0.0"
)
@app.exception_handler(RequestValidationError)
async def validation_error_handler(request, exc):
    errors = [
        {
            "loc": error["loc"],
            "msg": error["msg"],
            "type": error["type"]
        }
        for error in exc.errors()
    ]

    return JSONResponse(
        status_code=422,
        content={"detail": errors}
    )

class TransactionRequest(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        allow_inf_nan=False
    )

    Time: float = Field(strict=True, ge=0)

    V1: float = Field(strict=True)
    V2: float = Field(strict=True)
    V3: float = Field(strict=True)
    V4: float = Field(strict=True)
    V5: float = Field(strict=True)
    V6: float = Field(strict=True)
    V7: float = Field(strict=True)
    V8: float = Field(strict=True)
    V9: float = Field(strict=True)
    V10: float = Field(strict=True)
    V11: float = Field(strict=True)
    V12: float = Field(strict=True)
    V13: float = Field(strict=True)
    V14: float = Field(strict=True)
    V15: float = Field(strict=True)
    V16: float = Field(strict=True)
    V17: float = Field(strict=True)
    V18: float = Field(strict=True)
    V19: float = Field(strict=True)
    V20: float = Field(strict=True)
    V21: float = Field(strict=True)
    V22: float = Field(strict=True)
    V23: float = Field(strict=True)
    V24: float = Field(strict=True)
    V25: float = Field(strict=True)
    V26: float = Field(strict=True)
    V27: float = Field(strict=True)
    V28: float = Field(strict=True)

    Amount: float = Field(strict=True, ge=0)


@app.get("/")
def root():
    return {
        "message": "Credit Card Fraud Detection API is running",
        "status": "online"
    }
@app.get("/health")
def health():

    database_status = "healthy"

    try:
        test_connection()
    except Exception:
        database_status = "unavailable"

    model_status = "healthy" if MODEL_AVAILABLE else "unavailable"

    overall_status = (
        "healthy"
        if database_status == "healthy" and MODEL_AVAILABLE
        else "degraded"
    )

    return {
        "status": overall_status,
        "api": "healthy",
        "database": database_status,
        "model": model_status
    }
@app.post("/predict")
def predict(request: TransactionRequest):

    if not MODEL_AVAILABLE:
        raise HTTPException(
            status_code=503,
            detail="Prediction model is unavailable"
        )

    try:
        from src.pipeline import process_transaction

        transaction = request.model_dump()

        result = process_transaction(transaction)

        return {
            "transaction_id": result["transaction_id"],
            "prediction_id": result["prediction_id"],
            "fraud_probability": result["fraud_probability"],
            "predicted_class": result["predicted_class"],
            "prediction": (
                "Fraudulent"
                if result["predicted_class"] == 1
                else "Legitimate"
            ),
            "threshold": float(threshold),
            "model": "XGBoost"
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database operation failed"
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Prediction failed due to an internal error"
        )
