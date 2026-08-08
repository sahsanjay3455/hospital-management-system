from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.deps import (
    get_current_user,
    require_admin,
)
from app.models.user import User


router = APIRouter(
    prefix="/api/v1/users",
    tags=["Users"],
)


@router.get("/me-test")
def me_test(
    current_user: Annotated[
        User,
        Depends(get_current_user)
    ],
):

    return {
        "message": "Authentication successful",
        "user_id": current_user.id,
        "username": current_user.username,
        "role": current_user.role,
    }


@router.get("/admin-test")
def admin_test(
    current_user: Annotated[
        User,
        Depends(require_admin)
    ],
):

    return {
        "message": "Admin authorization successful",
        "user_id": current_user.id,
        "username": current_user.username,
        "role": current_user.role,
    }