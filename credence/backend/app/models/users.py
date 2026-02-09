from beanie import Document, Indexed
from datetime import datetime
from typing import Optional

from pydantic import EmailStr

from .enums import UserRole, RegistrationStatus
from app.models.enums import KYCStatus

class User(Document):
    full_name: str

    email: Indexed(str, unique=True)
    phone_number: Indexed(str, unique=True)
    pan_number: Indexed(str, unique=True)
    aadhar_number: Indexed(str, unique=True)

    password_hash: str
    cibil_score: int = 0
    monthly_income: Optional[float] = None
    employment_type: Optional[str] = None
    employment_years: Optional[int] = None
    role: UserRole = UserRole.CUSTOMER
    kyc_status: KYCStatus = KYCStatus.PENDING
    is_active: bool = True
    created_at: datetime = datetime.utcnow()

    banking_credentials_sent: bool = False
    banking_credentials_sent_by: Optional[str] = None
    banking_credentials_sent_at: Optional[datetime] = None

    class Settings:
        name = "users"
        indexes = ["role"]   # ✅ ONLY non-Indexed fields


class InternalUser(Document):
    full_name: str
    email: EmailStr
    password_hash: str

    role: UserRole
    status: RegistrationStatus = RegistrationStatus.PENDING

    # ✅ ADMIN APPROVAL AUDIT FIELDS
    approved_by: Optional[str] = None
    approved_at: Optional[datetime] = None

    created_at: datetime = datetime.utcnow()
    updated_at: Optional[datetime] = None

    class Settings:
        name = "internal_users"

