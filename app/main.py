from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI, HTTPException, Request, status

from app.classifier import StudentCareClassifier
from app.schemas import ErrorResponse, PredictRequest, PredictResponse


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    try:
        app.state.classifier = StudentCareClassifier()
        app.state.model_error = None
    except Exception as error:
        app.state.classifier = None
        app.state.model_error = str(error)
    yield


app = FastAPI(
    title="StudentCare AI",
    description="Classification localisée des difficultés étudiantes",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/")
def root() -> dict[str, str]:
    return {
        "name": "StudentCare AI",
        "description": "API de classification des difficultés étudiantes",
    }


@app.get("/health")
def health(request: Request) -> dict[str, str]:
    if getattr(request.app.state, "classifier", None) is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Modèle indisponible",
        )
    return {"status": "ok"}


@app.post(
    "/predict",
    response_model=PredictResponse,
    responses={503: {"model": ErrorResponse}},
)
def predict(payload: PredictRequest, request: Request) -> PredictResponse:
    classifier = getattr(request.app.state, "classifier", None)
    if classifier is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Modèle indisponible",
        )

    try:
        result = classifier.predict(payload.message)

        scores = [r["score"] for r in result["all_results"]]
        uncertain = scores[0] < 0.40 or (
            len(scores) > 1 and scores[0] - scores[1] < 0.10
        )

        return PredictResponse(
            category=result["category"],
            score=result["score"],
            all_results=result["all_results"],
            uncertain=uncertain,
        )
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    except Exception as error:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erreur lors de l'inférence",
        ) from error
