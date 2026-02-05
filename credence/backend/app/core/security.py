from fastapi import Depends, HTTPException, status
from app.models.users import InternalUser
from app.models.enums import UserRole, RegistrationStatus


# ======================================================
# GET CURRENT OPS USER
# (Account / Document / Loan / Repayment Officers)
# ======================================================
async def get_current_ops_user() -> InternalUser:
    ops_user = await InternalUser.find_one(
        {
            "role": {
                "$in": [
                    UserRole.ACCOUNT_APPROVAL_OFFICER,
                    UserRole.DOCUMENT_VERIFICATION_OFFICER,
                    UserRole.LOAN_APPROVAL_OFFICER,
                    UserRole.REPAYMENT_TRACKING_OFFICER
                ]
            }
        }
    )

    # 🔧 DEV MODE: auto-create OPS user if not exists
    if not ops_user:
        ops_user = InternalUser(
            full_name="Ops Officer",
            email="ops@bank.com",
            password_hash="ops",
            role=UserRole.LOAN_APPROVAL_OFFICER,
            status=RegistrationStatus.APPROVED
        )
        await ops_user.insert()

    return ops_user


# ======================================================
# GET CURRENT ADMIN
# ======================================================
async def get_current_admin() -> InternalUser:
    admin = await InternalUser.find_one(
        InternalUser.role == UserRole.ADMIN
    )

    # 🔧 DEV MODE: auto-create admin if not exists
    if not admin:
        admin = InternalUser(
            full_name="System Admin",
            email="admin@bank.com",
            password_hash="admin",
            role=UserRole.ADMIN,
            status=RegistrationStatus.APPROVED
        )
        await admin.insert()

    return admin
