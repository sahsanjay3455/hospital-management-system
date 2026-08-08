from fastapi import FastAPI

from app.database.base import Base
from app.database.database import engine
from app.models import Admin, User, Volunteer

from app.api.routes.auth import router as auth_router
from app.api.routes.users import router as users_router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Hospital Management System API",
    description="Backend API for the Hospital Management System",
    version="1.0.0",
)


app.include_router(auth_router)
app.include_router(users_router)


@app.get("/")
def root():

    return {
        "message": "Hospital Management System API is running",
        "version": "1.0.0",
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }