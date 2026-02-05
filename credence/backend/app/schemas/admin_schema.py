from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, List
from app.models.loans import LoanStatus

# --- Customer History View ---
class CustomerListResponse(BaseModel):
    id: str
    full_name: str
    email: EmailStr
    pan_number: Optional[str] = None
    phone_number: str
    joined_at: datetime  # When they created the account (History)
    is_active: bool

# --- Loan Application View ---
class LoanApplicationResponse(BaseModel):
    loan_id: str
    customer_name: str
    customer_email: str
    loan_type: str
    amount: float
    status: LoanStatus
    applied_at: datetime # When they applied (History)

# --- Action Request ---
class LoanActionRequest(BaseModel):
    status: LoanStatus  # APPROVED or REJECTED
    admin_comment: str  # e.g., "Documents valid" or "Low CIBIL score"
