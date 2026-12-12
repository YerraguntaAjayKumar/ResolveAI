import os
import time
import httpx

from dotenv import load_dotenv
from urllib.parse import quote

load_dotenv()

AUTH_URL = os.getenv(
    "AUTH_SERVICE_URL",
    "http://127.0.0.1:8001"
)

RAG_URL = os.getenv(
    "RAG_SERVICE_URL",
    "http://127.0.0.1:8002"
)


class APIError(Exception):

    def __init__(self, message, status_code=None):
        super().__init__(message)
        self.status_code = status_code


def request(method, base_url, endpoint,
            token=None, timeout=10, **kwargs):

    method = method.upper()
    headers = {}

    if token:
        headers["Authorization"] = f"Bearer {token}"

    attempts = 2 if method == "GET" else 1

    for attempt in range(attempts):

        try:
            response = httpx.request(
                method,
                f"{base_url.rstrip('/')}{endpoint}",
                headers=headers,
                timeout=timeout,
                **kwargs
            )

            response.raise_for_status()
            return response.json()

        except httpx.HTTPStatusError as error:

            try:
                detail = error.response.json().get(
                    "detail", "Request failed"
                )
            except ValueError:
                detail = "Request failed"

            raise APIError(
                str(detail),
                error.response.status_code
            ) from error

        except httpx.TimeoutException as error:

            if attempt + 1 == attempts:
                raise APIError(
                    "Service request timed out"
                ) from error

            time.sleep(0.5)

        except httpx.RequestError as error:

            if attempt + 1 == attempts:
                raise APIError(
                    "Unable to connect to service"
                ) from error

            time.sleep(0.5)


def register(username, password):
    return request(
        "POST", AUTH_URL, "/register",
        json={
            "username": username,
            "password": password
        }
    )


def login(username, password):
    return request(
        "POST", AUTH_URL, "/login",
        json={
            "username": username,
            "password": password
        }
    )


def get_profile(token):
    return request(
        "GET", AUTH_URL, "/me",
        token=token
    )


def ask_question(question, token, top_k=3):
    return request(
        "POST", RAG_URL, "/ask",
        token=token,
        timeout=90,
        json={
            "question": question,
            "top_k": top_k
        }
    )


def get_documents(token):
    return request(
        "GET", RAG_URL, "/documents",
        token=token
    )


def upload_document(filename, content, token):
    return request(
        "POST", RAG_URL, "/upload",
        token=token,
        timeout=120,
        files={
            "file": (filename, content)
        }
    )


def delete_document(filename, token):
    return request(
        "DELETE", RAG_URL,
        f"/documents/{quote(filename, safe='')}",
        token=token
    )


def check_health():

    results = {}

    for name, url in [
        ("auth", AUTH_URL),
        ("rag", RAG_URL)
    ]:

        try:
            results[name] = request(
                "GET", url, "/health",
                timeout=3
            )

        except APIError:
            results[name] = {
                "status": "unavailable"
            }

    return results
