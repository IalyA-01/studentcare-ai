import os
from pathlib import Path
from typing import TypedDict

from transformers import pipeline


CATEGORIES = [
    "difficultés académiques",
    "difficultés financières",
    "stress et motivation",
    "problèmes administratifs",
    "orientation universitaire",
]


class ClassificationResult(TypedDict):
    category: str
    score: float
    all_results: list[dict[str, object]]


class StudentCareClassifier:
    """Classify student difficulties with the local zero-shot model."""

    def __init__(self, model_path: str | Path | None = None) -> None:
        os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
        os.environ.setdefault("HF_HUB_OFFLINE", "1")

        configured_path = model_path or os.getenv(
            "MODEL_PATH",
            Path(__file__).resolve().parent.parent / "models/studentcare-model",
        )
        self.model_path = Path(configured_path)

        if not self.model_path.is_dir():
            raise FileNotFoundError(
                f"Model directory not found: {self.model_path}. "
                "Run scripts/download_model.py first."
            )

        self.classifier = pipeline(
            "zero-shot-classification",
            model=str(self.model_path),
            tokenizer=str(self.model_path),
        )

    def classify(self, text: str) -> ClassificationResult:
        """Return the top category and all category scores for a text."""
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Text must be a non-empty string.")

        prediction = self.classifier(
            text,
            candidate_labels=CATEGORIES,
            multi_label=False,
        )

        all_results = [
            {"category": category, "score": float(score)}
            for category, score in zip(
                prediction["labels"],
                prediction["scores"],
                strict=True,
            )
        ]

        top_result = all_results[0]
        return ClassificationResult(
            category=str(top_result["category"]),
            score=float(top_result["score"]),
            all_results=all_results,
        )

    def predict(self, text: str) -> ClassificationResult:
        """Alias for classify, matching the public API method name."""
        return self.classify(text)


Classifier = StudentCareClassifier
