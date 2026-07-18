from fastapi import APIRouter

from app.core.security import hash_password, verify_password

router = APIRouter(
    prefix="/test",
    tags=["Test"],
)


@router.get("/hash")
def test_hash():
    password = "123456"
    hashed = hash_password(password)

    return {
        "password": password,
        "hashed": hashed,
        "verified": verify_password(password, hashed),
    }