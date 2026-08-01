# Mini Bank API

A simple FastAPI-based banking backend with authentication, account management, and money transfer support.

## Features

- User registration and login
- Account creation
- Fund transfer between accounts
- Health check endpoint
- PostgreSQL-backed persistence through SQLAlchemy

## Project Structure

```text
app/
  main.py              # FastAPI application entrypoint
  database.py         # SQLAlchemy database setup
  config.py           # Configuration placeholder
  security.py         # Placeholder security module

models/
  user.py             # User model
  account.py          # Account model
  transaction.py      # Transaction model

routes/
  auth.py             # Authentication endpoints
  account.py          # Account endpoints
  transaction.py      # Transfer endpoints

schemas/
  auth.py             # Authentication request/response schemas
  user.py             # User schemas
  account.py          # Account schemas
  transaction.py      # Transfer request schema

services/
  auth_services.py    # Authentication business logic
  account_service.py  # Account service logic
  transaction_service.py

utils/
  security.py         # Password hashing and verification
  jwt.py              # JWT token creation
  account_number.py   # Helper for account numbers
  reference.py        # Helper for transaction references
```

## Requirements

Python 3.10+ is recommended.

Install dependencies:

```bash
pip install fastapi uvicorn sqlalchemy python-dotenv passlib[bcrypt] PyJWT
```

If you are using the project virtual environment, activate it first:

```bash
.
venv\Scripts\activate
```

On Linux/macOS:

```bash
source venv/bin/activate
```

## Environment Variables

The app reads the database URL from the environment variable `DATABASE_URL`.

Example:

```bash
set DATABASE_URL=postgresql://postgres:password@localhost:5432/bank
```

On Linux/macOS:

```bash
export DATABASE_URL=postgresql://postgres:password@localhost:5432/bank
```

If no environment variable is set, the app uses a default local PostgreSQL URL:

```text
postgresql://postgres:password@localhost:5432/bank
```

## Running the Application

From the project root:

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

If you are using the project virtual environment:

```bash
.
venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

The server should start and be accessible at:

```text
http://127.0.0.1:8000
```

## API Endpoints

### Health Check

```bash
curl http://127.0.0.1:8000/health
```

Response:

```json
{
  "status": "OK"
}
```

### Authentication

Register a user:

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "John Doe",
    "email": "john@example.com",
    "password": "password123",
    "phone": "1234567890"
  }'
```

Login:

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "password123"
  }'
```

### Accounts

Create an account:

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/accounts/?user_id=1" \
  -H "Content-Type: application/json" \
  -d '{
    "account_name": "Savings",
    "initial_deposit": 1000
  }'
```

Get an account by account number:

```bash
curl http://127.0.0.1:8000/api/v1/accounts/1234567890
```

### Transactions

Transfer funds:

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/transactions/transfer" \
  -H "Content-Type: application/json" \
  -d '{
    "sender_account_number": "1234567890",
    "receiver_account_number": "0987654321",
    "amount": 250,
    "description": "Payment"
  }'
```

## Database Setup

This project uses SQLAlchemy with PostgreSQL.

Make sure PostgreSQL is running and the database exists.

Example:

```sql
CREATE DATABASE bank;
```

You may also need to create the tables by initializing the ORM models. The project currently expects the database connection to be available at startup.

## Notes

- The API is currently configured to run locally.
- Authentication uses JWT tokens.
- Passwords are hashed with bcrypt through Passlib.
- If you encounter import or startup errors, make sure your virtual environment is activated and the dependencies above are installed.

## Troubleshooting

### Module not found

If you see an error like `ModuleNotFoundError`, install the missing dependency:

```bash
pip install <package-name>
```

### Server does not start

Check:

- Python version
- Virtual environment activation
- PostgreSQL availability
- `DATABASE_URL` configuration

## Next Steps

Possible improvements:

- Add database migration support
- Add automated tests
- Add API documentation customization
- Add environment-based configuration files
- Add Docker support
