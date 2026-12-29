from pydantic import BaseModel, Field


MAX_MESSAGE_LENGTH = 2000


class PredictRequest(BaseModel):
    message: str = Field(min_length=1, max_length=MAX_MESSAGE_LENGTH)


class ClassificationScore(BaseModel):
    category: str
    score: float


class PredictResponse(BaseModel):
    category: str
    score: float
    all_results: list[ClassificationScore]
    uncertain: bool = False


class ErrorResponse(BaseModel):
    detail: str
