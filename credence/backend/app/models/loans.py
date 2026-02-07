from beanie import Document, Link
from pydantic import Field
from datetime import datetime
from enum import Enum
from typing import Optional
from app.models.users import User  

class LoanStatus(str, Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


class Loan(Document):
    customer: Link[User]  
    loan_type: str       
    amount: float
    reason: str
    status: LoanStatus = LoanStatus.PENDING
    applied_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    admin_comment: Optional[str] = None

    class Settings:
        name = "loans"

