from pydantic import BaseModel, EmailStr
from app.models.enums import RegistrationStatus
from typing import Optional

class AdminApprovalRequest(BaseModel):
    officer_email: EmailStr
    action: RegistrationStatus

class AdminDecisionRequest(BaseModel):
    approved: bool
    remarks: Optional[str] = None