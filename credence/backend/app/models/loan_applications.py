from beanie import Document
from datetime import datetime
from typing import List, Optional
from app.models.enums import LoanType, LoanStatus

class LoanApplication(Document):
    user_id: str
    loan_type: LoanType
    loan_amount: float
    tenure_months: int
    interest_rate: float

    emi_amount: float
    credit_score: int
    risk_level: str
    foir: float
    documents: List[str] = []
    status: LoanStatus = LoanStatus.SUBMITTED

    ops_decision_by: Optional[str] = None
    admin_decision_by: Optional[str] = None

    created_at: datetime = datetime.utcnow()
    updated_at: Optional[datetime] = None

    class Settings:
        name = "loan_applications"
