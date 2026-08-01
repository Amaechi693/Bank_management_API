import random

from sqlalchemy.orm import Session
from fastapi import HTTPException

from models.account import Account
from models.user import User
from schemas.account import AccountCreate


class AccountService:

    @staticmethod
    def generate_account_number():
        return str(random.randint(1000000000, 9999999999))

    @staticmethod
    def create_account(
        user_id: int,
        account: AccountCreate,
        db: Session,
    ):

        user = db.query(User).filter(
            User.id == user_id
        ).first()

        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found."
            )

        new_account = Account(
            account_number=AccountService.generate_account_number(),
            account_name=account.account_name,
            balance=account.initial_deposit,
            user_id=user.id,
        )

        db.add(new_account)
        db.commit()
        db.refresh(new_account)

        return new_account

    @staticmethod
    def get_account(
        account_number: str,
        db: Session,
    ):
        account = db.query(Account).filter(
            Account.account_number == account_number
        ).first()

        if not account:
            raise HTTPException(
                status_code=404,
                detail="Account not found."
            )

        return account

    @staticmethod
    def get_balance(
        account_number: str,
        db: Session,
    ):
        account = AccountService.get_account(
            account_number,
            db
        )

        return {
            "account_number": account.account_number,
            "balance": account.balance
        }