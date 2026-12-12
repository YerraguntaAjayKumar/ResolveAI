import os
import jwt

from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
from pwdlib import PasswordHash

load_dotenv()

password_hasher = PasswordHash.recommended()


def hash_password(password):
    return password_hasher.hash(password)


def verify_password(password, hashed_password):
    return password_hasher.verify(
        password,
        hashed_password
    )


def get_secret():
    secret = os.getenv("JWT_SECRET", "")

    if len(secret) < 32:
        raise RuntimeError(
            "Configure a strong JWT_SECRET"
        )

    return secret


def create_access_token(username, role):
    now = datetime.now(timezone.utc)

    minutes = int(
        os.getenv(
            "ACCESS_TOKEN_EXPIRE_MINUTES",
            "30"
        )
    )

    payload = {
        "sub": username,
        "role": role,
        "iat": now,
        "exp": now + timedelta(minutes=minutes),
        "iss": "resolveai-auth",
        "aud": "resolveai"
    }

    return jwt.encode(
        payload,
        get_secret(),
        algorithm="HS256"
    )


def decode_access_token(token):
    return jwt.decode(
        token,
        get_secret(),
        algorithms=["HS256"],
        issuer="resolveai-auth",
        audience="resolveai",
        options={
            "require": [
                "sub", "role", "exp",
                "iat", "iss", "aud"
            ]
        }
    )
