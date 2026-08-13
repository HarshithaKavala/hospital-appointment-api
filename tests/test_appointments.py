def create_patient(client):
    response = client.post(
        "/patients",
        json={
            "name": "Alice Johnson",
            "email": "alice@example.com",
            "phone": "9876543210",
        },
    )

    return response.json()["id"]


def create_doctor(client):
    response = client.post(
        "/doctors",
        json={
            "name": "Dr. John Smith",
            "specialization": "Cardiology",
        },
    )

    return response.json()["id"]


def test_create_appointment(client):
    patient_id = create_patient(client)
    doctor_id = create_doctor(client)

    response = client.post(
        "/appointments",
        json={
            "patient_id": patient_id,
            "doctor_id": doctor_id,
            "appointment_start": "2026-08-14T10:00:00",
            "appointment_end": "2026-08-14T11:00:00",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert "id" in data
    assert data["patient_id"] == patient_id
    assert data["doctor_id"] == doctor_id


def test_get_appointments(client):
    patient_id = create_patient(client)
    doctor_id = create_doctor(client)

    client.post(
        "/appointments",
        json={
            "patient_id": patient_id,
            "doctor_id": doctor_id,
            "appointment_start": "2026-08-14T10:00:00",
            "appointment_end": "2026-08-14T11:00:00",
        },
    )

    response = client.get("/appointments")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_appointment_by_id(client):
    patient_id = create_patient(client)
    doctor_id = create_doctor(client)

    create_response = client.post(
        "/appointments",
        json={
            "patient_id": patient_id,
            "doctor_id": doctor_id,
            "appointment_start": "2026-08-14T10:00:00",
            "appointment_end": "2026-08-14T11:00:00",
        },
    )

    appointment_id = create_response.json()["id"]

    response = client.get(f"/appointments/{appointment_id}")

    assert response.status_code == 200
    assert response.json()["id"] == appointment_id


def test_get_missing_appointment(client):
    response = client.get(
        "/appointments/550e8400-e29b-41d4-a716-446655440000"
    )

    assert response.status_code == 404


def test_missing_patient(client):
    doctor_id = create_doctor(client)

    response = client.post(
        "/appointments",
        json={
            "patient_id": "550e8400-e29b-41d4-a716-446655440000",
            "doctor_id": doctor_id,
            "appointment_start": "2026-08-14T10:00:00",
            "appointment_end": "2026-08-14T11:00:00",
        },
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Patient not found"


def test_missing_doctor(client):
    patient_id = create_patient(client)

    response = client.post(
        "/appointments",
        json={
            "patient_id": patient_id,
            "doctor_id": "550e8400-e29b-41d4-a716-446655440000",
            "appointment_start": "2026-08-14T10:00:00",
            "appointment_end": "2026-08-14T11:00:00",
        },
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Doctor not found"


def test_overlapping_appointment_rejected(client):
    patient_id = create_patient(client)
    doctor_id = create_doctor(client)

    first_response = client.post(
        "/appointments",
        json={
            "patient_id": patient_id,
            "doctor_id": doctor_id,
            "appointment_start": "2026-08-14T10:00:00",
            "appointment_end": "2026-08-14T11:00:00",
        },
    )

    assert first_response.status_code == 201

    overlapping_response = client.post(
        "/appointments",
        json={
            "patient_id": patient_id,
            "doctor_id": doctor_id,
            "appointment_start": "2026-08-14T10:30:00",
            "appointment_end": "2026-08-14T11:30:00",
        },
    )

    assert overlapping_response.status_code == 409


def test_back_to_back_appointment_allowed(client):
    patient_id = create_patient(client)
    doctor_id = create_doctor(client)

    first_response = client.post(
        "/appointments",
        json={
            "patient_id": patient_id,
            "doctor_id": doctor_id,
            "appointment_start": "2026-08-14T10:00:00",
            "appointment_end": "2026-08-14T11:00:00",
        },
    )

    assert first_response.status_code == 201

    second_response = client.post(
        "/appointments",
        json={
            "patient_id": patient_id,
            "doctor_id": doctor_id,
            "appointment_start": "2026-08-14T11:00:00",
            "appointment_end": "2026-08-14T12:00:00",
        },
    )

    assert second_response.status_code == 201