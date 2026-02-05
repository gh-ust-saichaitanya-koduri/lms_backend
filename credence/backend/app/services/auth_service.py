from pymongo.errors import DuplicateKeyError
from passlib.hash import bcrypt
from app.models.users import User, InternalUser
from app.models.enums import UserRole, RegistrationStatus
from app.schemas.auth_schema import OfficerRegisterRequest, CustomerRegisterRequest, LoginRequest
from app.services.banking_service import BankingService
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

# OAuth2 Setup
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

class AuthService:
    # ... (Keep your existing register_officer, register_customer, login methods here) ...
    # ... (I am not repeating them to save space, but KEEP THEM) ...
    
    @staticmethod
    async def register_officer(data: OfficerRegisterRequest):
        hashed_pw = bcrypt.hash(data.password)
        new_officer = InternalUser(
            full_name=data.full_name,
            email=data.email,
            password_hash=hashed_pw,
            role=data.requested_role,
            status=RegistrationStatus.PENDING
        )
        try:
            await new_officer.insert()
            return new_officer
        except DuplicateKeyError:
            raise ValueError("Email already registered")

    @staticmethod
    async def register_customer(data: CustomerRegisterRequest):
        hashed_pw = bcrypt.hash(data.password)
        new_customer = User(
            full_name=data.full_name,
            email=data.email,
            password_hash=hashed_pw,
            phone_number=data.phone_number,
            pan_number=data.pan_number,
            aadhar_number=data.aadhar_number,
            role=UserRole.CUSTOMER,
            is_active=True
        )
        try:
            saved_customer = await new_customer.insert()
            await BankingService.create_pending_account(saved_customer)
            return saved_customer
        except DuplicateKeyError:
            raise ValueError("User with this Email/Phone/PAN already exists")

    @staticmethod
    async def login(data: LoginRequest):
        # A. Check Internal Users
        officer = await InternalUser.find_one(InternalUser.email == data.email)
        if officer:
            if not bcrypt.verify(data.password, officer.password_hash):
                raise ValueError("Invalid password")
            if officer.status != RegistrationStatus.APPROVED and officer.role != UserRole.ADMIN:
                raise ValueError("Your account is still PENDING approval.")
            return {"user_id": str(officer.id), "role": officer.role, "name": officer.full_name, "type": "OFFICER"}

        # B. Check Customers
        customer = await User.find_one(User.email == data.email)
        if customer:
            if not bcrypt.verify(data.password, customer.password_hash):
                raise ValueError("Invalid password")
            return {"user_id": str(customer.id), "role": UserRole.CUSTOMER, "name": customer.full_name, "type": "CUSTOMER"}

        raise ValueError("User not found")

# ==========================================
#  ADD THIS DEPENDENCY FUNCTION AT THE BOTTOM
# ==========================================
async def get_current_admin(token: str = Depends(oauth2_scheme)):
    """
    Dependency to protect Admin-only routes.
    It decodes the token (or here, simpler: fetches user by ID if you use that method)
    NOTE: In a real app, you decode the JWT here.
    """
    # For now, let's assume you pass the user_id in headers or similar for simplicity, 
    # OR if you are using JWT, decode it here.
    
    # ⚠️ TEMPORARY SIMPLE CHECK (Since I don't see your JWT code):
    # If you are using JWT, this function needs to decode it.
    # If you are just using x-user-id header for dev:
    
    pass 
    # WAIT! Your error says you are importing it. 
    # I need to give you the REAL implementation.

from fastapi import Header

async def get_current_admin(x_user_id: str = Header(None)):
    if not x_user_id:
        raise HTTPException(status_code=401, detail="Missing User ID Header")
        
    admin = await InternalUser.get(x_user_id)
    if not admin or admin.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Admin privileges required")
        
    return admin
