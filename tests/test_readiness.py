from unittest.mock import MagicMock

from fastapi.testclient import TestClient

from auth_service.main import app as auth_app
from rag_service.main import app as rag_app


def test_auth_readiness_success(monkeypatch):
    connection = MagicMock()

    monkeypatch.setattr(
        "auth_service.main.get_connection",
        lambda: connection
    )

    response = TestClient(auth_app).get("/ready")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ready",
        "database": "connected"
    }

    connection.execute.assert_called_once_with(
        "SELECT id FROM users LIMIT 1"
    )
    connection.close.assert_called_once()


def test_auth_readiness_failure(monkeypatch):
    def unavailable():
        raise RuntimeError("Database unavailable")

    monkeypatch.setattr(
        "auth_service.main.get_connection",
        unavailable
    )

    response = TestClient(auth_app).get("/ready")

    assert response.status_code == 503
    assert response.json()["detail"] == "Database unavailable"


def test_auth_readiness_query_failure(monkeypatch):
    connection = MagicMock()
    connection.execute.side_effect = RuntimeError("Query failed")

    monkeypatch.setattr(
        "auth_service.main.get_connection",
        lambda: connection
    )

    response = TestClient(auth_app).get("/ready")

    assert response.status_code == 503
    connection.close.assert_called_once()


def test_rag_readiness_success(monkeypatch):
    collection = MagicMock()
    collection.count.return_value = 3

    monkeypatch.setattr(
        "rag_service.main.get_collection",
        lambda: collection
    )

    response = TestClient(rag_app).get("/ready")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ready",
        "vector_store": "connected",
        "indexed_chunks": 3
    }

    collection.count.assert_called_once()


def test_rag_readiness_failure(monkeypatch):
    def unavailable():
        raise RuntimeError("Vector store unavailable")

    monkeypatch.setattr(
        "rag_service.main.get_collection",
        unavailable
    )

    response = TestClient(rag_app).get("/ready")

    assert response.status_code == 503
    assert response.json()["detail"] == "Vector store unavailable"


def test_rag_readiness_empty_collection(monkeypatch):
    collection = MagicMock()
    collection.count.return_value = 0

    monkeypatch.setattr(
        "rag_service.main.get_collection",
        lambda: collection
    )

    response = TestClient(rag_app).get("/ready")

    assert response.status_code == 200
    assert response.json()["indexed_chunks"] == 0
