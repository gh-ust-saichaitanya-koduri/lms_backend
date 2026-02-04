from pydantic import BaseModel, Field
from decimal import Decimal

class LoanApplyRequest(BaseModel):
    loan_type: str
    amount: Decimal = Field(..., gt=0)
    tenure_months: int

