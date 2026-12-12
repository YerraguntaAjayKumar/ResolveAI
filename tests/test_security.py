from fastapi.testclient import TestClient

from rag_service import main
from auth_service.security import create_access_token

client = TestClient(main.app)


def test_missing_token():

    response = client.get("/documents")

    assert response.status_code == 401


def test_invalid_token():

    response = client.get(
        "/documents",
        headers={
            "Authorization": "Bearer invalid"
        }
    )

    assert response.status_code == 401


def test_expired_token(monkeypatch):

    monkeypatch.setenv(
        "ACCESS_TOKEN_EXPIRE_MINUTES", "-1"
    )

    token = create_access_token(
        "testuser", "employee"
    )

    response = client.get(
        "/documents",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 401


def test_employee_upload_denied(employee_headers):

    response = client.post(
        "/upload",
        headers=employee_headers,
        files={
            "file": ("test.txt", b"Test content")
        }
    )

    assert response.status_code == 403


def test_employee_delete_denied(employee_headers):

    response = client.delete(
        "/documents/test.txt",
        headers=employee_headers
    )

    assert response.status_code == 403


def test_employee_list(
    monkeypatch, employee_headers
):

    monkeypatch.setattr(
        main,
        "list_documents",
        lambda: ["test.txt"]
    )

    response = client.get(
        "/documents",
        headers=employee_headers
    )

    assert response.status_code == 200
    assert response.json()["documents"] == ["test.txt"]


def test_admin_upload(monkeypatch, admin_headers):

    monkeypatch.setattr(
        main,
        "add_document",
        lambda filename, content: 1
    )

    response = client.post(
        "/upload",
        headers=admin_headers,
        files={
            "file": ("test.txt", b"Test content")
        }
    )

    assert response.status_code == 201
    assert response.json()["chunks"] == 1


def test_admin_delete(monkeypatch, admin_headers):

    monkeypatch.setattr(
        main,
        "delete_document",
        lambda filename: True
    )

    response = client.delete(
        "/documents/test.txt",
        headers=admin_headers
    )

    assert response.status_code == 200
