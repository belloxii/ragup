from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


def test_health_endpoint_returns_healthy_status() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_root_endpoint_identifies_ragup_api() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["name"] == "RAGUP API"
