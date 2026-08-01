

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from models.account import Account
from models.transaction import Transaction
from schemas.transaction import TransferRequest

router = APIRouter(prefix="/transactions", tags=["Transactions"])


@router.post("/transfer")
def transfer(
    transfer: TransferRequest,
    db: Session = Depends(get_db)
):
    sender = db.query(Account).filter(
        Account.account_number == transfer.sender_account_number
    ).first()

    receiver = db.query(Account).filter(
        Account.account_number == transfer.receiver_account_number
    ).first()

    if not sender:
        raise HTTPException(status_code=404, detail="Sender account not found")

    if not receiver:
        raise HTTPException(status_code=404, detail="Receiver account not found")

    if sender.balance < transfer.amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")

    sender.balance -= transfer.amount
    receiver.balance += transfer.amount

    transaction = Transaction(
        amount=transfer.amount,
        description=transfer.description,
        sender_account_id=sender.id,
        receiver_account_id=receiver.id,
        status="SUCCESS"
    )

    db.add(transaction)
    db.commit()
    db.refresh(transaction)

    return {
        "message": "Transfer successful",
        "reference": transaction.reference
    }


@router.get("/{reference}")
def get_transaction(reference: str, db: Session = Depends(get_db)):
    transaction = db.query(Transaction).filter(
        Transaction.reference == reference
    ).first()

    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")

    return transaction