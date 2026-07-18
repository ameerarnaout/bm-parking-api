from app.core.security import hash_password
from app.db.database import SessionLocal
from app.models.role import Role
from app.models.user import User


def seed():
    db = SessionLocal()

    try:
        role = db.query(Role).filter_by(name="Admin").first()

        if role is None:
            role = Role(name="Admin")
            db.add(role)
            db.commit()
            db.refresh(role)

        user = db.query(User).filter_by(
            email="admin@bmparking.com"
        ).first()

        if user is None:
            db.add(
                User(
                    first_name="Admin",
                    last_name="User",
                    email="admin@bmparking.com",
                    password=hash_password("123456"),
                    is_active=True,
                    role_id=role.id,
                )
            )
            db.commit()

    finally:
        db.close()


if __name__ == "__main__":
    seed()