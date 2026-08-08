import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database.base import Base
from app.database.database import get_db

from app.models.user import User
from app.models.admin import Admin
from app.models.volunteer import Volunteer

from app.core.security import hash_password


# ============================================================
# Test Database
# ============================================================

TEST_DATABASE_URL = "sqlite://"

engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={
        "check_same_thread": False,
    },
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


# ============================================================
# Database Fixture
# ============================================================

@pytest.fixture()
def db_session():

    Base.metadata.create_all(bind=engine)

    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)


# ============================================================
# Override FastAPI Database Dependency
# ============================================================

@pytest.fixture()
def client(db_session):

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


# ============================================================
# Create Test Users
# ============================================================

@pytest.fixture()
def create_test_users(db_session):

    admin = User(
        username="testadmin",
        email="admin@test.com",
        password_hash=hash_password("Admin@123"),
        role="ADMIN",
        is_active=True,
    )

    volunteer = User(
        username="testvolunteer",
        email="volunteer@test.com",
        password_hash=hash_password("Volunteer@123"),
        role="VOLUNTEER",
        is_active=True,
    )

    db_session.add_all([
        admin,
        volunteer,
    ])

    db_session.commit()

    db_session.refresh(admin)
    db_session.refresh(volunteer)

    admin_profile = Admin(
        user_id=admin.id,
        full_name="Test Administrator",
        phone="9999999999",
    )

    volunteer_profile = Volunteer(
        user_id=volunteer.id,
        full_name="Test Volunteer",
        phone="8888888888",
        address="Test Hospital",
        status="ACTIVE",
    )

    db_session.add_all([
        admin_profile,
        volunteer_profile,
    ])

    db_session.commit()

    return {
        "admin": admin,
        "volunteer": volunteer,
    }