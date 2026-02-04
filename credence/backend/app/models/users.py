from beanie import Document, Indexed
from datetime import datetime
from typing import Optional
from .enums import UserRole, RegistrationStatus
from app.models.enums import KYCStatus

class User(Document):
    full_name: str

    email: Indexed(str, unique=True)

    phone_number: Indexed(str, unique=True)
    
    password_hash: str

    pan_number: Indexed(str, unique=True)
    aadhar_number: Indexed(str, unique=True)
    
    monthly_income: float
    employment_type: str 
    employment_years: int
    
    kyc_status: KYCStatus = KYCStatus.PENDING
    created_at: datetime = datetime.utcnow()

    class Settings:
        name = "users"

class InternalUser(Document):
    full_name: str
    email: Indexed(str, unique=True)
    password_hash: str
    role: UserRole
    status: RegistrationStatus = RegistrationStatus.PENDING
    created_at: datetime = datetime.utcnow()

    class Settings:
        name = "internal_users"
