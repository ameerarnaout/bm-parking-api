from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.api.test import router as test_router
from app.core.config import settings
from app.db.init_db import init_db


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)


@app.on_event("startup")
def startup():
    init_db()


@app.get("/")
def root():
    return {
        "message": f"{settings.APP_NAME} is running",
    }


app.include_router(auth_router)
app.include_router(test_router)