from pymongo.errors import DuplicateKeyError
from app.models.users import User, InternalUser
from app.models.enums import UserRole, RegistrationStatus
from app.repositories.user_repo import UserRepository
from app.schemas.auth_schema import OfficerRegisterRequest, CustomerRegisterRequest, LoginRequest
from passlib.hash import bcrypt


class AuthService:
    @staticmethod
    async def register_officer(data: OfficerRegisterRequest) -> InternalUser:
        if await UserRepository.get_by_email(data.email):
            raise ValueError("Email already exists. Please login.")
        
        hashed_pw = bcrypt.hash(data.password)
        
        officer = InternalUser(
            full_name=data.full_name,
            email=data.email,
            password_hash=hashed_pw,
            role=data.requested_role,
            status=RegistrationStatus.PENDING
        )
        return await UserRepository.create_officer(officer)

    @staticmethod
    async def register_customer(data: CustomerRegisterRequest) -> User:
        hashed_pw = bcrypt.hash(data.password)

        new_customer = User(
            full_name=data.full_name,
            email=data.email,
            password_hash=hashed_pw,
            phone_number=data.phone_number,
            pan_number=data.pan_number,
            aadhar_number=data.aadhar_number,
            cibil_score=750 
        )
        
        try:
            saved_user = await new_customer.insert()
            from app.services.banking_service import BankingService
            await BankingService.create_pending_account(saved_user)
            
            return saved_user
            
        except DuplicateKeyError as e:
            error_msg = str(e.details) if e.details else str(e)
            if "email" in error_msg:
                raise ValueError("Email already registered.")
            elif "phone_number" in error_msg:
                raise ValueError("Phone number already registered.")
            elif "pan_number" in error_msg:
                raise ValueError("PAN number already registered.")
            elif "aadhar_number" in error_msg:
                raise ValueError("Aadhar number already registered.")
            else:
                raise ValueError("Duplicate entry detected.")


    @staticmethod
    async def login(data: LoginRequest):
        officer = await InternalUser.find_one(InternalUser.email == data.email)
        if officer:
            if not bcrypt.verify(data.password, officer.password_hash):
                raise ValueError("Invalid password")
            if officer.status != RegistrationStatus.APPROVED:
                raise ValueError("Account is pending approval.")
            return {
                "user_id": str(officer.id),
                "role": officer.role,
                "name": officer.full_name,
                "type": "INTERNAL"
            }

        customer = await User.find_one(User.email == data.email)
        if customer:
            if not bcrypt.verify(data.password, customer.password_hash):
                raise ValueError("Invalid password")
            return {
                "user_id": str(customer.id),
                "role": UserRole.CUSTOMER,
                "name": customer.full_name,
                "type": "CUSTOMER"
            }

        raise ValueError("User not found")
