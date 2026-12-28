def test_create_owner(client):

    response = client.post(
        "/api/owners",
        json={
            "name": "Test Owner",
            "email": "test-owner@example.com",
            "phone": "9876543210"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Test Owner"

    assert data["email"] == "test-owner@example.com"

    assert "id" in data


def test_get_owners(client):

    client.post(
        "/api/owners",
        json={
            "name": "Another Owner",
            "email": "another-owner@example.com"
        }
    )

    response = client.get("/api/owners")

    assert response.status_code == 200

    assert isinstance(response.json(), list)


def test_duplicate_owner_email(client):

    owner = {
        "name": "Duplicate Test",
        "email": "duplicate@example.com"
    }

    first = client.post(
        "/api/owners",
        json=owner
    )

    second = client.post(
        "/api/owners",
        json=owner
    )

    assert first.status_code == 201

    assert second.status_code == 409