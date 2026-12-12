import pytest

from auth_service.database import get_user
from auth_service.security import decode_access_token


def test_health(auth_client):

    response = auth_client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_registration(registered_user):

    assert registered_user["username"] == "testuser"
    assert registered_user["role"] == "employee"


def test_password_not_plaintext(registered_user):

    user = get_user("testuser")

    assert user["password_hash"] != "Test@12345"


def test_duplicate_registration(
    auth_client, registered_user
):

    response = auth_client.post(
        "/register",
        json={
            "username": "testuser",
            "password": "Test@12345"
        }
    )

    assert response.status_code == 409


def test_login(auth_client, registered_user):

    response = auth_client.post(
        "/login",
        json={
            "username": "testuser",
            "password": "Test@12345"
        }
    )

    assert response.status_code == 200

    token = response.json()["access_token"]
    payload = decode_access_token(token)

    assert payload["sub"] == "testuser"
    assert payload["role"] == "employee"


def test_wrong_password(
    auth_client, registered_user
):

    response = auth_client.post(
        "/login",
        json={
            "username": "testuser",
            "password": "WrongPassword"
        }
    )

    assert response.status_code == 401


def test_unknown_user(auth_client):

    response = auth_client.post(
        "/login",
        json={
            "username": "unknown",
            "password": "Unknown123"
        }
    )

    assert response.status_code == 401


def test_admin_login(auth_client, registered_admin):

    response = auth_client.post(
        "/login",
        json={
            "username": "testadmin",
            "password": "Admin@12345"
        }
    )

    assert response.status_code == 200

    payload = decode_access_token(
        response.json()["access_token"]
    )

    assert payload["role"] == "admin"


def test_privilege_escalation(auth_client):

    response = auth_client.post(
        "/register",
        json={
            "username": "fakeadmin",
            "password": "Password123",
            "role": "admin"
        }
    )

    assert response.status_code == 201
    assert response.json()["role"] == "employee"


def test_missing_token(auth_client):

    response = auth_client.get("/me")

    assert response.status_code == 401


@pytest.mark.parametrize(
    "password",
    ["", "123", "short"]
)
def test_invalid_password(auth_client, password):

    response = auth_client.post(
        "/register",
        json={
            "username": "testuser",
            "password": password
        }
    )

    assert response.status_code == 422
