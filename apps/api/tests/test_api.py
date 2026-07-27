from fastapi.testclient import TestClient

from admet_api.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_prediction_contract() -> None:
    response = client.post("/v1/predictions", json={"endpoint": "herg", "molecules": [{"compound_id": "CMP-1", "smiles": "CCO"}]})
    assert response.status_code == 200
    prediction = response.json()["predictions"][0]
    assert 0 <= prediction["value"] <= 1
    assert prediction["lower"] <= prediction["upper"]
    assert "model_version" in prediction

def test_invalid_smiles() -> None:
    response = client.post("/v1/predictions", json={"endpoint": "herg", "molecules": [{"compound_id": "BAD", "smiles": "not smiles"}]})
    assert response.status_code == 422
