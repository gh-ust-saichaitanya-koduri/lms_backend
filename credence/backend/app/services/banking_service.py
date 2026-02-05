import random
import string
from datetime import datetime
from bson import ObjectId
from fastapi import HTTPException, BackgroundTasks

from app.models.applications import BankAccount
from app.models.users import User, InternalUser
from app.models.enums import BankAccountStatus, UserRole
from app.services.email_service import EmailService


class BankingService:

    @staticmethod
    def generate_account_number() -> str:
        return "".join(random.choices(string.digits, k=12))

    @staticmethod
    async def create_pending_account(user: User):
        account = BankAccount(
            user=user,
            status=BankAccountStatus.PENDING,
        )
        await account.insert()

    @staticmethod
    async def approve_account(
        customer_id: str,
        officer: InternalUser,
        background_tasks: BackgroundTasks,
    ):
        if officer.role != UserRole.ACCOUNT_APPROVAL_OFFICER:
            raise HTTPException(
                status_code=403,
                detail="Only Account Approval Officer can approve accounts",
            )

        try:
            customer_oid = ObjectId(customer_id)
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid customer id")

        # ✅ CORRECT Beanie Link query
        account = await BankAccount.find_one(
            {"user.$id": customer_oid, "status": BankAccountStatus.PENDING}
        )

        if not account:
            raise HTTPException(
                status_code=404,
                detail="No pending bank account found for this customer",
            )

        # Generate unique account number
        while True:
            acc_no = BankingService.generate_account_number()
            if not await BankAccount.find_one(
                BankAccount.account_number == acc_no
            ):
                break

        account.account_number = acc_no
        account.status = BankAccountStatus.ACTIVE
        account.approved_by = officer
        account.approved_at = datetime.utcnow()
        await account.save()

        customer = await User.get(customer_oid)

        # ✅ Send email async
        background_tasks.add_task(
            EmailService.send_account_approval_email,
            to_email=customer.email,
            customer_name=customer.full_name,
            account_no=acc_no,
            ifsc=account.ifsc_code,
        )

        return account
