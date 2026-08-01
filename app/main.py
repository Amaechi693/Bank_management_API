from fastapi import FastAPI

from routes.auth import router as auth_router
from routes.account import router as account_router
from routes.transaction import router as transaction_router

app = FastAPI(
    title="Mini Bank API",
    description="A simple bank transfer backend built with FastAPI",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Mini Bank API",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "OK"
    }


app.include_router(
    auth_router,
    prefix="/api/v1/auth",
    tags=["Authentication"]
)

app.include_router(
    account_router,
    prefix="/api/v1/accounts",
    tags=["Accounts"]
)

app.include_router(
    transaction_router,
    prefix="/api/v1/transactions",
    tags=["Transactions"]
)