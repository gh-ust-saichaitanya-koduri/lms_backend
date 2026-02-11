from beanie import Document
from datetime import date, datetime
from typing import Optional


class Repayment(Document):
    loan_id: str

    installment_no: int

    due_date: date   # ✅ DATE ONLY

    emi: float       # ✅ matches service
    principal: float
    interest: float

    outstanding_balance: float

    status: str = "PENDING"
    paid_amount: Optional[float] = None
    paid_at: Optional[datetime] = None

    class Settings:
        name = "repayments"
