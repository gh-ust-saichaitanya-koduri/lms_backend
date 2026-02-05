import re
from typing import Optional
from pydantic import BaseModel, EmailStr, Field, field_validator
from app.models.enums import UserRole


PASSWORD_REGEX = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"
PAN_REGEX = r"^[A-Z]{5}[0-9]{4}[A-Z]{1}$"

class CustomerRegisterRequest(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    password: str = Field(..., description="Min 8 chars, 1 Upper, 1 Lower, 1 Digit, 1 Special")
    phone_number: str = Field(..., pattern=r"^[6-9]\d{9}$", description="Indian mobile number")
    pan_number: str = Field(..., min_length=10, max_length=10)
    aadhar_number: str = Field(..., description="12 digits")

    @field_validator('password')
    def validate_password(cls, v):
        if not re.match(PASSWORD_REGEX, v):
            raise ValueError("Password too weak. Min 8 chars, 1 Upper, 1 Lower, 1 Digit, 1 Special")
        return v

    @field_validator('pan_number')
    def validate_pan(cls, v):
        v = v.upper()
        if not re.match(PAN_REGEX, v):
            raise ValueError("Invalid PAN format.")
        return v

    @field_validator('aadhar_number')
    def validate_aadhar(cls, v):
        clean_number = v.replace(" ", "")
        if not clean_number.isdigit() or len(clean_number) != 12:
            raise ValueError("Aadhar must be 12 digits.")
        return f"{clean_number[:4]} {clean_number[4:8]} {clean_number[8:]}"

class OfficerRegisterRequest(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    password: str
    requested_role: UserRole

    class Config:
        use_enum_values = True

    @field_validator('requested_role')
    def prevent_admin(cls, v):
        if v == UserRole.ADMIN:
            raise ValueError("Cannot register as ADMIN.")
        return v
    
    @field_validator('password')
    def validate_password(cls, v):
        if not re.match(PASSWORD_REGEX, v):
             raise ValueError("Password too weak.")
        return v

class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: str
    full_name: str
    email: str
    role: Optional[UserRole] = None
    status: Optional[str] = None
    
    class Config:
        from_attributes = True
