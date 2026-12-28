from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health():

    response = client.get("/healthz")

    assert response.status_code == 200

    assert response.json()["status"] == "healthy"


def test_openapi():

    response = client.get("/openapi.json")

    assert response.status_code == 200

    assert "paths" in response.json()


def test_invalid_pet():

    response = client.post(
        "/api/pets",
        json={
            "name": "",
            "species": "Dog",
            "age": -5,
            "owner_id": 1
        }
    )

    assert response.status_code == 422