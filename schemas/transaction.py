from pydantic import BaseModel


class TransferRequest(BaseModel):
    sender_account_number: str
    receiver_account_number: str
    amount: float
    description: str | None = None
