from sqlalchemy.orm import Session
from fastapi import HTTPException

from models.user import User
from schemas.user import UserCreate, UserLogin
from utils.security import hash_password, verify_password
from utils.jwt import create_access_token


class AuthService:

    @staticmethod
    def register(user: UserCreate, db: Session):
        existing = db.query(User).filter(User.email == user.email).first()

        if existing:
            raise HTTPException(
                status_code=400,
                detail="Email already exists."
            )

        new_user = User(
            full_name=user.full_name,
            email=user.email,
            password=hash_password(user.password),
            phone=user.phone,
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return new_user

    @staticmethod
    def login(user: UserLogin, db: Session):
        db_user = db.query(User).filter(
            User.email == user.email
        ).first()

        if not db_user:
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password."
            )

        if not verify_password(
            user.password,
            db_user.password
        ):
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password."
            )

        token = create_access_token(
            {"sub": db_user.email}
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }