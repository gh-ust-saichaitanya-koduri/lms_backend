from fastapi import Depends, HTTPException, status
from app.models.users import InternalUser
from app.models.enums import UserRole
from app.models.enums import UserRole, RegistrationStatus

async def get_current_ops_user() -> InternalUser:
    ops_user = await InternalUser.find_one(
        {"role": {"$in": [
            UserRole.LOAN_OFFICER,
            UserRole.VERIFIER,
            UserRole.DISBURSER,
            UserRole.EMI_MANAGER
        ]}}
    )

    
    if not ops_user:
        ops_user = InternalUser(
            full_name="Ops Officer",
            email="ops@bank.com",
            password_hash="ops",
            role=UserRole.LOAN_OFFICER,
            status=RegistrationStatus.APPROVED
        )
        await ops_user.insert()

    return ops_user


async def get_current_admin() -> InternalUser:
    admin = await InternalUser.find_one(
        InternalUser.role == UserRole.ADMIN
    )

    if not admin:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Admin not authorized"
        )

    return admin