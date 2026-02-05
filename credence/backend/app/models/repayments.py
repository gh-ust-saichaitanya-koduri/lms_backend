from beanie import Document
from datetime import date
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

    class Settings:
        name = "repayments"
