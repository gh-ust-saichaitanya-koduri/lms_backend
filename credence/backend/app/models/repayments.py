from beanie import Document
from datetime import datetime
from typing import Optional

class Repayment(Document):
    loan_application_id: str
    emi_number: int
    emi_amount: float
    due_date: datetime
    status: str = "PENDING" 

    paid_on: Optional[datetime] = None

    class Settings:
        name = "repayments"
