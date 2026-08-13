def test_create_patient(client):
    response = client.post(
        "/patients",
        json={
            "name": "Alice Johnson",
            "email": "alice@example.com",
            "phone": "9876543210",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert "id" in data
    assert data["name"] == "Alice Johnson"
    assert data["email"] == "alice@example.com"


def test_get_patients(client):
    client.post(
        "/patients",
        json={
            "name": "Alice Johnson",
            "email": "alice@example.com",
            "phone": "9876543210",
        },
    )

    response = client.get("/patients")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_patient_by_id(client):
    create_response = client.post(
        "/patients",
        json={
            "name": "Bob Smith",
            "email": "bob@example.com",
            "phone": "1234567890",
        },
    )

    patient_id = create_response.json()["id"]

    response = client.get(f"/patients/{patient_id}")

    assert response.status_code == 200
    assert response.json()["id"] == patient_id


def test_get_missing_patient(client):
    response = client.get(
        "/patients/550e8400-e29b-41d4-a716-446655440000"
    )

    assert response.status_code == 404


def test_duplicate_patient_email(client):
    patient = {
        "name": "Alice Johnson",
        "email": "alice@example.com",
        "phone": "9876543210",
    }

    first_response = client.post("/patients", json=patient)
    second_response = client.post("/patients", json=patient)

    assert first_response.status_code == 201
    assert second_response.status_code == 409