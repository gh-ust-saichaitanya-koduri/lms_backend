from beanie import Document, Link
from pydantic import Field
from datetime import datetime
from enum import Enum
from typing import Optional
from app.models.users import User  # Importing your existing User model

class LoanStatus(str, Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"

class Loan(Document):
    customer: Link[User]  # Link to the Customer who applied
    loan_type: str        # e.g., "Personal", "Home"
    amount: float
    reason: str
    status: LoanStatus = LoanStatus.PENDING
    
    # History Tracking
    applied_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Admin Remarks (Why it was rejected/approved)
    admin_comment: Optional[str] = None

    class Settings:
        name = "loans"

