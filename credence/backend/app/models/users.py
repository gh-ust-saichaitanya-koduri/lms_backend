from beanie import Document, Indexed
from datetime import datetime
from typing import Optional
from app.models.enums import UserRole, RegistrationStatus

class User(Document):
    full_name: str
    email: Indexed(str, unique=True)
    phone_number: Indexed(str, unique=True)
    password_hash: str
    pan_number: Indexed(str, unique=True)
    aadhar_number: Indexed(str, unique=True)
    cibil_score: int = 0
    role: UserRole = UserRole.CUSTOMER
    is_active: bool = True
    created_at: datetime = datetime.utcnow()

    class Settings:
        name = "users"
        indexes = ["email", "role"]

class InternalUser(Document):
    full_name: str
    email: Indexed(str, unique=True)
    password_hash: str
    role: UserRole
    status: RegistrationStatus = RegistrationStatus.PENDING
    created_at: datetime = datetime.utcnow()

    class Settings:
        name = "internal_users"
