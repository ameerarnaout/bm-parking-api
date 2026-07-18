from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_login_success():
    response = client.post(
        "/auth/login",
        json={
            "email": "admin@bmparking.com",
            "password": "123456",
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert "access_token" in body


def test_login_invalid_password():
    response = client.post(
        "/auth/login",
        json={
            "email": "admin@bmparking.com",
            "password": "wrong",
        },
    )

    assert response.status_code == 401


def test_login_unknown_email():
    response = client.post(
        "/auth/login",
        json={
            "email": "abc@test.com",
            "password": "123456",
        },
    )

    assert response.status_code == 401