from pydantic import BaseModel, EmailStr
from app.models.enums import RegistrationStatus

class AdminApprovalRequest(BaseModel):
    officer_email: EmailStr
    action: RegistrationStatus

