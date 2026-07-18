from app.db.database import Base, engine

from app.db.seed import seed

# استيراد الموديلات حتى يتم تسجيلها لدى SQLAlchemy
from app.models.role import Role  # noqa: F401
from app.models.user import User  # noqa: F401


def init_db() -> None:
    seed()