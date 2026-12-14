
from fastapi.testclient import TestClient
from api import app


client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200


def test_health():
    response = client.get("/health")

    assert response.json()["status"] == "healthy"


def test_invalid_repository():
    response = client.post(
        "/analyze",
        json={"repository_name": "unknown"}
    )

    assert response.status_code == 404


def test_invalid_request():
    response = client.post(
        "/analyze",
        json={}
    )

    assert response.status_code == 422


def test_analyze_repository():
    response = client.post(
        "/analyze",
        json={"repository_name": "CodeIntel"}
    )

    assert response.status_code == 200
    assert "total_files" in response.json()
    assert "total_functions" in response.json()
    assert "graph_metrics" in response.json()

def test_invalid_github_url():
    response = client.post(
        "/analyze/github",
        json={"repository_url": "https://google.com"}
    )

    assert response.status_code == 400