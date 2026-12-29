from fastapi.testclient import TestClient

import app.main as main


class FakeClassifier:
    def predict(self, text: str) -> dict:
        if not text.strip():
            raise ValueError("Text must be a non-empty string.")
        return {
            "category": "difficultés financières",
            "score": 0.55,
            "all_results": [
                {"category": "difficultés financières", "score": 0.55}
            ],
        }


def test_root(monkeypatch) -> None:
    monkeypatch.setattr(main, "StudentCareClassifier", FakeClassifier)

    with TestClient(main.app) as client:
        response = client.get("/")

    assert response.status_code == 200
    assert response.json()["name"] == "StudentCare AI"


def test_health(monkeypatch) -> None:
    monkeypatch.setattr(main, "StudentCareClassifier", FakeClassifier)

    with TestClient(main.app) as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict(monkeypatch) -> None:
    monkeypatch.setattr(main, "StudentCareClassifier", FakeClassifier)

    with TestClient(main.app) as client:
        response = client.post(
            "/predict",
            json={"message": "Je ne peux pas payer mes frais de scolarité."},
        )

    assert response.status_code == 200
    assert response.json()["category"] == "difficultés financières"
    assert len(response.json()["all_results"]) == 1


def test_predict_rejects_empty_message(monkeypatch) -> None:
    monkeypatch.setattr(main, "StudentCareClassifier", FakeClassifier)

    with TestClient(main.app) as client:
        response = client.post("/predict", json={"message": " "})

    assert response.status_code == 422


def test_predict_rejects_long_message(monkeypatch) -> None:
    monkeypatch.setattr(main, "StudentCareClassifier", FakeClassifier)

    with TestClient(main.app) as client:
        response = client.post("/predict", json={"message": "a" * 2001})

    assert response.status_code == 422
