from pymongo.errors import DuplicateKeyError
from passlib.hash import bcrypt
from app.models.users import User, InternalUser
from app.models.enums import UserRole, RegistrationStatus
from app.schemas.auth_schema import OfficerRegisterRequest, CustomerRegisterRequest, LoginRequest
from app.services.banking_service import BankingService  
from fastapi import HTTPException, status

class AuthService:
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
            raise HTTPException(status_code=400, detail="Email already registered")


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
            if await User.find_one(User.email == data.email):
                raise HTTPException(status_code=400, detail="Email already registered")
            if await User.find_one(User.phone_number == data.phone_number):
                raise HTTPException(status_code=400, detail="Phone number already registered")
            raise HTTPException(status_code=400, detail="User with this PAN or Aadhar already exists")


    @staticmethod
    async def login(data: LoginRequest):
        officer = await InternalUser.find_one(InternalUser.email == data.email)
        if officer:
            if not bcrypt.verify(data.password, officer.password_hash):
                raise HTTPException(status_code=400, detail="Invalid password")
            
            if officer.status != RegistrationStatus.APPROVED and officer.role != UserRole.ADMIN:
                raise HTTPException(status_code=403, detail="Your account is still PENDING approval.")

            return {
                "user_id": str(officer.id),
                "role": officer.role,
                "name": officer.full_name,
                "type": "OFFICER"
            }


        customer = await User.find_one(User.email == data.email)
        if customer:
            if not bcrypt.verify(data.password, customer.password_hash):
                raise HTTPException(status_code=400, detail="Invalid password")
            
            return {
                "user_id": str(customer.id),
                "role": customer.role,
                "name": customer.full_name,
                "type": "CUSTOMER"
            }

        raise HTTPException(status_code=404, detail="User not found")


async def get_current_admin():
    admin = await InternalUser.find_one(InternalUser.email == "admin@bank.com")
    
    if not admin:
        raise HTTPException(status_code=500, detail="System Error: Default Admin not initialized.")
        
    if admin.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Access Forbidden: Admins only.")
        
    return admin
