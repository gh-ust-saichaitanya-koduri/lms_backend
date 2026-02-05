from beanie import Document
from datetime import date
from typing import Optional


class Repayment(Document):
    loan_id: str
    installment_no: int
    due_date: date
    emi: float
    principal: float
    interest: float
    outstanding_balance: float
    paid: bool = False

    class Settings:
        name = "repayments"
