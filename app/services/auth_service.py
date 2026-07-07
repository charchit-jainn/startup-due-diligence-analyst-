from sqlalchemy.orm import Session

from app.database.models import User
from app.core.security import hash_password
from app.core.security import verify_password
from app.models.user import UserRegister


class AuthService:

    @staticmethod
    def register(
        db: Session,
        user: UserRegister,
    ) -> User | None:

        existing_user = db.query(User).filter(
            User.email == user.email
        ).first()

        if existing_user:

            return None

        new_user = User(

            username=user.username,

            email=user.email,

            password=hash_password(
                user.password,
            ),

        )

        db.add(new_user)

        db.commit()

        db.refresh(new_user)

        return new_user

    @staticmethod
    def login(
        db: Session,
        email: str,
        password: str,
    ) -> User | None:

        user = db.query(User).filter(
            User.email == email
        ).first()

        if not user:

            return None

        if not verify_password(
            password,
            user.password,
        ):

            return None

        return user