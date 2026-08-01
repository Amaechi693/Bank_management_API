from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from models.user import User
from models.account import Account
from schemas.account import AccountCreate

router = APIRouter(prefix="/accounts", tags=["Accounts"])


@router.post("/")
def create_account(
    account: AccountCreate,
    user_id: int,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    new_account = Account(
        account_name=account.account_name,
        balance=account.initial_deposit,
        user_id=user.id
    )

    db.add(new_account)
    db.commit()
    db.refresh(new_account)

    return new_account


@router.get("/{account_number}")
def get_account(account_number: str, db: Session = Depends(get_db)):
    account = db.query(Account).filter(
        Account.account_number == account_number
    ).first()

    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    return account