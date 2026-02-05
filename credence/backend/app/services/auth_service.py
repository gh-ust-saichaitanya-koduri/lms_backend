from pymongo.errors import DuplicateKeyError
from passlib.context import CryptContext
from fastapi import HTTPException, status

from app.models.users import User, InternalUser
from app.models.enums import UserRole, RegistrationStatus
from app.schemas.auth_schema import (
    OfficerRegisterRequest,
    CustomerRegisterRequest,
    LoginRequest,
)
from app.services.banking_service import BankingService

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class AuthService:
    # =========================
    # PASSWORD HELPERS
    # =========================
    @staticmethod
    def hash_password(password: str) -> str:
        return pwd_context.hash(password)

    @staticmethod
    def verify_password(password: str, hashed_password: str) -> bool:
        return pwd_context.verify(password, hashed_password)

    # =========================
    # OFFICER REGISTRATION
    # =========================
    @staticmethod
    async def register_officer(data: OfficerRegisterRequest) -> InternalUser:
        officer = InternalUser(
            full_name=data.full_name,
            email=data.email,
            password_hash=AuthService.hash_password(data.password),
            role=data.requested_role,
            status=RegistrationStatus.PENDING,  # admin approval required
        )

        try:
            await officer.insert()
            return officer

        except DuplicateKeyError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Officer with this email already exists",
            )

    # =========================
    # CUSTOMER REGISTRATION
    # =========================
    @staticmethod
    async def register_customer(data: CustomerRegisterRequest) -> User:
        customer = User(
            full_name=data.full_name,
            email=data.email,
            password_hash=AuthService.hash_password(data.password),
            phone_number=data.phone_number,
            pan_number=data.pan_number,
            aadhar_number=data.aadhar_number,
            role=UserRole.CUSTOMER,
            is_active=True,
        )

        try:
            saved_customer = await customer.insert()

            # ✅ Create PENDING bank account (NO EMAIL HERE)
            await BankingService.create_pending_account(saved_customer)

            return saved_customer

        except DuplicateKeyError:
            if await User.find_one(User.email == data.email):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already registered",
                )
            if await User.find_one(User.phone_number == data.phone_number):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Phone number already registered",
                )

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this PAN or Aadhar already exists",
            )

    # =========================
    # LOGIN (OFFICER + CUSTOMER)
    # =========================
    @staticmethod
    async def login(data: LoginRequest):
        # ---------- OFFICER LOGIN ----------
        officer = await InternalUser.find_one(InternalUser.email == data.email)
        if officer:
            if not AuthService.verify_password(
                data.password, officer.password_hash
            ):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Invalid password",
                )

            if (
                officer.status != RegistrationStatus.APPROVED
                and officer.role != UserRole.ADMIN
            ):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Your account is pending admin approval",
                )

            return {
                "user_id": str(officer.id),
                "role": officer.role,
                "name": officer.full_name,
                "type": "OFFICER",
            }

        # ---------- CUSTOMER LOGIN ----------
        customer = await User.find_one(User.email == data.email)
        if customer:
            if not AuthService.verify_password(
                data.password, customer.password_hash
            ):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Invalid password",
                )

            return {
                "user_id": str(customer.id),
                "role": customer.role,
                "name": customer.full_name,
                "type": "CUSTOMER",
            }

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
