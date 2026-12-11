
from pathlib import Path

import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from monitoring.prediction_logger import log_prediction
from monitoring.prediction_logger import (
    log_prediction,
    get_prediction_logs,
    get_monitoring_summary
)


PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "best_model.joblib"

app = FastAPI(
    title="ModelFlow AI API",
    description="Machine Learning Model Prediction API",
    version="1.0.0"
)


class PredictionRequest(BaseModel):
    features: dict


def load_model():
    if not MODEL_PATH.exists():
        return None

    return joblib.load(MODEL_PATH)


@app.get("/")
def home():
    return {
        "message": "Welcome to ModelFlow AI API",
        "status": "running"
    }


@app.get("/health")
def health():
    model = load_model()

    return {
        "api_status": "running",
        "model_status": "loaded" if model is not None else "not found"
    }


@app.post("/predict")
def predict(request: PredictionRequest):

    model = load_model()

    if model is None:
        raise HTTPException(
            status_code=404,
            detail="No trained model found. Train a model first."
        )

    try:
        expected_columns = list(model.feature_names_in_)
        input_data = request.features

        missing_columns = [
            column for column in expected_columns
            if column not in input_data
        ]

        extra_columns = [
            column for column in input_data
            if column not in expected_columns
        ]

        if missing_columns or extra_columns:
            raise HTTPException(
                status_code=400,
                detail={
                    "missing_columns": missing_columns,
                    "unexpected_columns": extra_columns
                }
            )

        input_df = pd.DataFrame(
            [[input_data[column] for column in expected_columns]],
            columns=expected_columns
        )

        prediction = model.predict(input_df)[0]

        if hasattr(prediction, "item"):
            prediction = prediction.item()

        model_name = type(model.named_steps["model"]).__name__

        # Save successful prediction in monitoring database
        log_prediction(
            input_data=input_data,
            prediction=prediction,
            model_name=model_name,
            status="success"
        )

        return {
            "prediction": prediction,
            "model": model_name,
            "status": "success"
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
@app.get("/monitoring/summary")
def monitoring_summary():
    return get_monitoring_summary()


@app.get("/monitoring/logs")
def monitoring_logs():
    return get_prediction_logs()