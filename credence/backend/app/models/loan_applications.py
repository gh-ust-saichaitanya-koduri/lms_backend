from datetime import datetime
from typing import Optional
from beanie import Document
from bson import ObjectId

from app.models.enums import LoanStatus


class LoanApplication(Document):
    user_id: Optional[ObjectId] = None
    loan_type: str
    loan_amount: float
    interest_rate: float
    tenure_months: int

    status: LoanStatus = LoanStatus.SUBMITTED

    ops_decision_by: Optional[str] = None
    admin_decision_by: Optional[str] = None

    created_at: datetime = datetime.utcnow()
    updated_at: Optional[datetime] = None

    class Settings:
        name = "loan_applications"
    
    class Config: # type: ignore
        arbitrary_types_allowed = True

