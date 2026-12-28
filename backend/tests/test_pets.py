def test_create_pet(client):

    owner_response = client.post(
        "/api/owners",
        json={
            "name": "Pet Test Owner",
            "email": "pet-owner@example.com"
        }
    )

    assert owner_response.status_code == 201

    owner_id = owner_response.json()["id"]

    response = client.post(
        "/api/pets",
        json={
            "name": "Bruno",
            "species": "Dog",
            "breed": "Labrador",
            "age": 3,
            "owner_id": owner_id
        }
    )

    assert response.status_code == 201

    assert response.json()["name"] == "Bruno"

    assert response.json()["owner_id"] == owner_id


def test_pet_requires_valid_owner(client):

    response = client.post(
        "/api/pets",
        json={
            "name": "Max",
            "species": "Dog",
            "owner_id": 999999
        }
    )

    assert response.status_code == 404


def test_invalid_pet_age(client):

    response = client.post(
        "/api/pets",
        json={
            "name": "Max",
            "species": "Dog",
            "age": -5,
            "owner_id": 1
        }
    )

    assert response.status_code == 422