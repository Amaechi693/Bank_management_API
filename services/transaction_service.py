from sqlalchemy.orm import Session
from fastapi import HTTPException

from models.account import Account
from models.transaction import Transaction
from schemas.transaction import TransferRequest


class TransactionService:

    @staticmethod
    def transfer(
        transfer: TransferRequest,
        db: Session,
    ):

        sender = db.query(Account).filter(
            Account.account_number ==
            transfer.sender_account_number
        ).first()

        receiver = db.query(Account).filter(
            Account.account_number ==
            transfer.receiver_account_number
        ).first()

        if not sender:
            raise HTTPException(
                status_code=404,
                detail="Sender account not found."
            )

        if not receiver:
            raise HTTPException(
                status_code=404,
                detail="Receiver account not found."
            )

        if sender.balance < transfer.amount:
            raise HTTPException(
                status_code=400,
                detail="Insufficient balance."
            )

        sender.balance -= transfer.amount
        receiver.balance += transfer.amount

        transaction = Transaction(
            amount=transfer.amount,
            sender_account_id=sender.id,
            receiver_account_id=receiver.id,
            description=transfer.description,
            status="SUCCESS",
        )

        db.add(transaction)
        db.commit()
        db.refresh(transaction)

        return transaction

    @staticmethod
    def get_transaction(
        reference: str,
        db: Session,
    ):
        transaction = db.query(Transaction).filter(
            Transaction.reference == reference
        ).first()

        if not transaction:
            raise HTTPException(
                status_code=404,
                detail="Transaction not found."
            )

        return transaction

    @staticmethod
    def transaction_history(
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

        transactions = db.query(Transaction).filter(
            (Transaction.sender_account_id == account.id) |
            (Transaction.receiver_account_id == account.id)
        ).all()

        return transactions