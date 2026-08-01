from pydantic import BaseModel, ConfigDict


class AccountCreate(BaseModel):
    account_name: str
    initial_deposit: float = 0.0


class AccountResponse(BaseModel):
    id: int
    account_number: str
    account_name: str
    balance: float
    user_id: int

    model_config = ConfigDict(from_attributes=True)