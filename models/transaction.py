import uuid
from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    ForeignKey,
    DateTime
)
from sqlalchemy.orm import relationship

from app.database import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)

    reference = Column(
        String(50),
        unique=True,
        default=lambda: str(uuid.uuid4())
    )

    amount = Column(Float, nullable=False)

    status = Column(
        String(20),
        default="SUCCESS"
    )

    description = Column(
        String(255),
        nullable=True
    )

    sender_account_id = Column(
        Integer,
        ForeignKey("accounts.id"),
        nullable=False
    )

    receiver_account_id = Column(
        Integer,
        ForeignKey("accounts.id"),
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    sender_account = relationship(
        "Account",
        foreign_keys=[sender_account_id],
        back_populates="sent_transactions"
    )

    receiver_account = relationship(
        "Account",
        foreign_keys=[receiver_account_id],
        back_populates="received_transactions"
    )