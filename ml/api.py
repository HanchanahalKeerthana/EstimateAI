
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import uvicorn
from fastapi.middleware.cors import CORSMiddleware

# Load the trained model saved in the ml folder
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "gradient_boosting_model.joblib"

saved_model = joblib.load(MODEL_PATH)
model = saved_model["model"]

app = FastAPI(
    title="EstimateAI ML API",
    description="Predicts software development effort using a trained ML model.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

class ProjectInput(BaseModel):
    estimated_effort: float = Field(gt=0)
    team_size: int = Field(gt=0)
    object_points: float = Field(ge=0)
    development_type: str = Field(min_length=1)
    application_domain: str = Field(min_length=1)
    programming_language: str = Field(min_length=1)


@app.get("/")
def home():
    return {"message": "EstimateAI ML API is running"}


@app.post("/predict")
def predict_effort(project: ProjectInput):
    try:
        input_data = pd.DataFrame([{
            "Estimated effort": project.estimated_effort,
            "Team size": project.team_size,
            "Object points": project.object_points,
            "Development type": project.development_type,
            "Application domain": project.application_domain,
            "Programming language used": project.programming_language,
        }])

        prediction = float(model.predict(input_data)[0])

        return {
            "predicted_effort": round(max(0.0, prediction), 2),
            "unit": "dataset effort units",
            "model": "Gradient Boosting",
        }

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="Unable to generate an effort prediction.",
        ) from exc


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
