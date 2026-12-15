import logging
import sqlite3
from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException

from auth_service.database import (
    init_db, create_user, get_user, get_connection
)

from auth_service.schemas import (
    RegisterRequest,
    LoginRequest,
    TokenResponse,
    UserResponse
)

from auth_service.security import (
    hash_password,
    verify_password,
    create_access_token
)

from auth_service.dependencies import get_current_user


@asynccontextmanager
async def lifespan(app):
    init_db()
    yield


app = FastAPI(
    title="ResolveAI Authentication Service",
    lifespan=lifespan
)


@app.get("/")
def home():
    return {"message": "Auth service running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/register", status_code=201, response_model=UserResponse)
def register(data: RegisterRequest):
    hashed = hash_password(data.password)

    try:
        user_id = create_user(
            data.username, hashed, "employee"
        )
    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Username already exists"
        )

    return {
        "id": user_id,
        "username": data.username,
        "role": "employee"
    }


@app.post("/login", response_model=TokenResponse)
def login(data: LoginRequest):
    user = get_user(data.username)

    if not user or not verify_password(
        data.password, user["password_hash"]
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    return {
        "access_token": create_access_token(
            user["username"], user["role"]
        ),
        "token_type": "bearer"
    }


@app.get("/me", response_model=UserResponse)
def profile(current=Depends(get_current_user)):
    user = get_user(current["sub"])

    if not user:
        raise HTTPException(
            status_code=401,
            detail="User no longer exists"
        )

    return user


logger = logging.getLogger(__name__)


@app.get("/ready")
def readiness():
    conn = None

    try:
        conn = get_connection()
        conn.execute("SELECT id FROM users LIMIT 1").fetchone()

        return {
            "status": "ready",
            "database": "connected"
        }

    except Exception:
        logger.exception("Database readiness check failed")
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )

    finally:
        if conn is not None:
            conn.close()

