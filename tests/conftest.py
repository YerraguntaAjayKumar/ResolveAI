import pytest

from fastapi.testclient import TestClient

from auth_service.main import app as auth_app
from auth_service.security import (
    create_access_token,
    hash_password
)
from auth_service.database import create_user


@pytest.fixture(autouse=True)
def test_environment(monkeypatch, tmp_path):

    monkeypatch.setenv(
        "DATABASE_PATH",
        str(tmp_path / "test_users.db")
    )

    monkeypatch.setenv(
        "JWT_SECRET",
        "test-secret-not-for-production-123456789"
    )

    monkeypatch.setenv(
        "ACCESS_TOKEN_EXPIRE_MINUTES",
        "30"
    )


@pytest.fixture
def auth_client():

    with TestClient(auth_app) as client:
        yield client


@pytest.fixture
def employee_headers():

    token = create_access_token(
        "employee_test",
        "employee"
    )

    return {
        "Authorization": f"Bearer {token}"
    }


@pytest.fixture
def admin_headers():

    token = create_access_token(
        "admin_test",
        "admin"
    )

    return {
        "Authorization": f"Bearer {token}"
    }


@pytest.fixture
def registered_user(auth_client):

    response = auth_client.post(
        "/register",
        json={
            "username": "testuser",
            "password": "Test@12345"
        }
    )

    assert response.status_code == 201

    return response.json()


@pytest.fixture
def registered_admin(auth_client):

    create_user(
        "testadmin",
        hash_password("Admin@12345"),
        role="admin"
    )

    return {"username": "testadmin"}
