from typing import Annotated

from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy.orm import Session

from app.core.auth import create_access_token, decode_access_token
from app.db.session import get_db
from app.schemas.auth import LoginRequest, TokenResponse
from app.services.auth_service import login

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.get("/token", response_model=TokenResponse)
def generate_token():
    return {
        "access_token": create_access_token(
            {
                "sub": "1",
                "email": "admin@bmparking.com",
            }
        )
    }


@router.post("/login", response_model=TokenResponse)
def login_user(
    request: LoginRequest,
    db: Session = Depends(get_db),
):
    token = login(
        db=db,
        email=request.email,
        password=request.password,
    )

    if token is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
        )

    return {
        "access_token": token,
    }


@router.get("/me")
def me(
    authorization: Annotated[str | None, Header()] = None,
):
    if authorization is None:
        raise HTTPException(
            status_code=401,
            detail="Authorization header missing",
        )

    payload = decode_access_token(
        authorization.removeprefix("Bearer ")
    )

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid token",
        )

    return payload