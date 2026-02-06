from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, List
from app.models.loans import LoanStatus
from app.models.enums import RegistrationStatus


class CustomerListResponse(BaseModel):
    id: str
    full_name: str
    email: EmailStr
    pan_number: Optional[str] = None
    phone_number: str
    joined_at: Optional[datetime] = None
    is_active: bool


class OfficerListResponse(BaseModel):
    id: str
    full_name: str
    email: EmailStr
    role: str
    status: str


class LoanApplicationResponse(BaseModel):
    loan_id: str
    customer_name: str
    customer_email: str
    loan_type: str
    amount: float
    status: str
    applied_at: datetime

    class Config:
        from_attributes = True


class LoanActionRequest(BaseModel):
    status: LoanStatus
    admin_comment: str


class AdminDecisionRequest(BaseModel):
    approved: bool
    remarks: Optional[str] = None
