from beanie import Document
from datetime import datetime
from typing import Optional, List
from app.models.enums import LoanStatus, LoanType


class LoanApplication(Document):
    user_id: str

    loan_type: LoanType
    loan_amount: float
    tenure_months: int

    # 🔧 FIX: make interest_rate backward-compatible
    interest_rate: Optional[float] = None

    emi_amount: float

    credit_score: int
    risk_level: str
    foir: float

    status: LoanStatus = LoanStatus.SUBMITTED

    documents: Optional[List[str]] = []

    ops_decision_by: Optional[str] = None
    admin_decision_by: Optional[str] = None

    admin_remarks: Optional[str] = None

    created_at: datetime = datetime.utcnow()
    updated_at: Optional[datetime] = None

    class Settings:
        name = "loan_applications"
