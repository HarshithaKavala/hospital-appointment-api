def test_create_doctor(client):
    response = client.post(
        "/doctors",
        json={
            "name": "Dr. John Smith",
            "specialization": "Cardiology",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert "id" in data
    assert data["name"] == "Dr. John Smith"
    assert data["specialization"] == "Cardiology"


def test_get_doctors(client):
    client.post(
        "/doctors",
        json={
            "name": "Dr. John Smith",
            "specialization": "Cardiology",
        },
    )

    response = client.get("/doctors")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_doctor_by_id(client):
    create_response = client.post(
        "/doctors",
        json={
            "name": "Dr. Sarah Brown",
            "specialization": "Neurology",
        },
    )

    doctor_id = create_response.json()["id"]

    response = client.get(f"/doctors/{doctor_id}")

    assert response.status_code == 200
    assert response.json()["id"] == doctor_id


def test_get_missing_doctor(client):
    response = client.get(
        "/doctors/550e8400-e29b-41d4-a716-446655440000"
    )

    assert response.status_code == 404