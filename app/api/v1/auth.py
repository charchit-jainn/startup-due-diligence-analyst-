from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from fastapi import Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.user import UserLogin
from app.models.user import UserRegister
from app.services.auth_service import AuthService

router = APIRouter(
    prefix="/api/v1/auth",
    tags=["Authentication"],
)


@router.post("/register")
def register(
    user: UserRegister,
    db: Session = Depends(get_db),
):

    created_user = AuthService.register(
        db,
        user,
    )

    if created_user is None:

        raise HTTPException(
            status_code=400,
            detail="Email already registered.",
        )

    return {
        "message": "User registered successfully.",
    }


@router.post("/login")
def login(
    request: Request,
    user: UserLogin,
    db: Session = Depends(get_db),
):

    logged_in_user = AuthService.login(
        db,
        user.email,
        user.password,
    )

    if logged_in_user is None:

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password.",
        )

    request.session["user"] = logged_in_user.email

    return {
        "message": "Login successful.",
    }


@router.get("/logout")
def logout(
    request: Request,
):

    request.session.clear()

    return RedirectResponse(
        url="/",
        status_code=302,
    )