from typing import Optional
from pydantic import BaseModel
from app.models.enums import LoanType

class LoanApplyRequest(BaseModel):
    loan_type: LoanType
    loan_amount: float
    tenure_months: int
    salary_months: int
    avg_balance: float
    bounce_count: int
    existing_emi: float
    
