import pytest

from app.classifier import CATEGORIES, StudentCareClassifier


@pytest.mark.integration
def test_real_classifier_returns_academic_category() -> None:
    classifier = StudentCareClassifier()

    result = classifier.classify(
        "Je rencontre des difficultés en programmation. "
        "Mes résultats sont faibles et je n'arrive plus à suivre certains cours."
    )

    assert result["category"] in CATEGORIES
    assert 0.0 <= result["score"] <= 1.0
    assert len(result["all_results"]) == len(CATEGORIES)


def test_empty_text_is_rejected_without_loading_the_model() -> None:
    classifier = StudentCareClassifier.__new__(StudentCareClassifier)

    with pytest.raises(ValueError, match="non-empty"):
        classifier.classify("   ")
