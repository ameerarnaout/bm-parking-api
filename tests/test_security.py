from app.core.security import hash_password
from app.core.security import verify_password


def test_hash_password():

    password = "123456"

    hashed = hash_password(password)

    assert hashed != password

    assert verify_password(password, hashed)