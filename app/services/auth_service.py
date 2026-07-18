from sqlalchemy.orm import Session

from app.core.auth import create_access_token
from app.core.security import verify_password
from app.repositories.user_repository import get_user_by_email


def login(
    db: Session,
    email: str,
    password: str,
) -> str | None:
    user = get_user_by_email(db, email)

    if user is None:
        return None

    if not verify_password(password, user.password):
        return None

    return create_access_token(
        {
            "sub": str(user.id),
            "email": user.email,
        }
    )