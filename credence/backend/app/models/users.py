from beanie import Document, Indexed
from datetime import datetime
from typing import Optional
from .enums import UserRole, RegistrationStatus

class User(Document):
    full_name: str
    
    # Unique Email
    email: Indexed(str, unique=True)
    
    # Unique Phone
    phone_number: Indexed(str, unique=True)
    
    password_hash: str
    
    # Unique PAN & Aadhar
    pan_number: Indexed(str, unique=True)
    aadhar_number: Indexed(str, unique=True)
    
    cibil_score: int = 0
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
