import jwt

from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from rag_service.security import decode_access_token

bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user(credentials=Depends(bearer_scheme)):

    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Authentication required",
            headers={"WWW-Authenticate": "Bearer"}
        )

    try:
        payload = decode_access_token(
            credentials.credentials
        )

        if payload["role"] not in {
            "employee", "admin"
        }:
            raise jwt.InvalidTokenError("Invalid role")

        return payload

    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"}
        )


def require_admin(user=Depends(get_current_user)):

    if user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin permission required"
        )

    return user

