from datetime import datetime, timezone
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.database.database import get_db
from app.models.user import User
from app.schemas.auth import (
    LoginRequest,
    LoginResponse,
    UserInfo,
)
from app.services.auth_service import (
    authenticate_user,
    generate_login_token,
)


router = APIRouter(
    prefix="/api/v1/auth",
    tags=["Authentication"],
)


@router.post(
    "/login",
    response_model=LoginResponse,
)
def login(
    login_data: LoginRequest,
    db: Annotated[
        Session,
        Depends(get_db)
    ],
):

    user = authenticate_user(
        db,
        login_data.email,
        login_data.password,
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={
                "WWW-Authenticate": "Bearer"
            },
        )

    user.last_login = datetime.now(timezone.utc)

    db.commit()
    db.refresh(user)

    token = generate_login_token(user)

    return LoginResponse(
        access_token=token,
        token_type="bearer",
        user=UserInfo(
            id=user.id,
            username=user.username,
            email=user.email,
            role=user.role,
        ),
    )


@router.get(
    "/me",
    response_model=UserInfo,
)
def get_me(
    current_user: Annotated[
        User,
        Depends(get_current_user)
    ],
):

    return UserInfo(
        id=current_user.id,
        username=current_user.username,
        email=current_user.email,
        role=current_user.role,
    )


@router.post("/logout")
def logout():

    return {
        "message": "Logout successful"
    }