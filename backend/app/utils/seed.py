from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.database.database import SessionLocal
from app.models.user import User
from app.models.admin import Admin
from app.models.volunteer import Volunteer


def create_users(db: Session):

    admin = db.query(User).filter(
        User.email == "admin@hospital.com"
    ).first()

    if not admin:

        admin = User(
            username="admin",
            email="admin@hospital.com",
            password_hash=hash_password("Admin@123"),
            role="ADMIN",
            is_active=True,
        )

        db.add(admin)
        db.commit()
        db.refresh(admin)

        admin_profile = Admin(
            user_id=admin.id,
            full_name="Hospital Administrator",
            phone="9999999999",
        )

        db.add(admin_profile)

    volunteer = db.query(User).filter(
        User.email == "volunteer@hospital.com"
    ).first()

    if not volunteer:

        volunteer = User(
            username="volunteer",
            email="volunteer@hospital.com",
            password_hash=hash_password("Volunteer@123"),
            role="VOLUNTEER",
            is_active=True,
        )

        db.add(volunteer)
        db.commit()
        db.refresh(volunteer)

        volunteer_profile = Volunteer(
            user_id=volunteer.id,
            full_name="Hospital Volunteer",
            phone="8888888888",
            address="Hospital",
            status="ACTIVE",
        )

        db.add(volunteer_profile)

    db.commit()


if __name__ == "__main__":

    db = SessionLocal()

    try:
        create_users(db)
        print("Seed users created successfully.")

    finally:
        db.close()