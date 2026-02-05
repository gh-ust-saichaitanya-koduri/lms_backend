import random
import string
from datetime import datetime
from fastapi import HTTPException, BackgroundTasks
from bson import ObjectId
from app.models.applications import BankAccount
from app.models.users import User, InternalUser
from app.models.enums import BankAccountStatus, UserRole
from app.services.email_service import EmailService


class BankingService:
    
    @staticmethod
    def generate_unique_number():
         return ''.join(random.choices(string.digits, k=12))

    @staticmethod
    async def create_pending_account(user: User):
        account = BankAccount(
            user=user,
            status=BankAccountStatus.PENDING,
            account_number=None,
            ifsc_code="BANK0001234"
        )
        await account.insert()

    @staticmethod
    async def approve_account(
        customer_id: str, 
        officer: InternalUser, 
        background_tasks: BackgroundTasks
    ):
       
        allowed_roles = [UserRole.ACCOUNT_APPROVAL_OFFICER, UserRole.ADMIN]
        if officer.role not in allowed_roles:
            raise HTTPException(status_code=403, detail="Not authorized to approve accounts.")
        try:
            customer_oid = ObjectId(customer_id)
        except:
            raise HTTPException(status_code=400, detail="Invalid Customer ID format.")
        
        account = await BankAccount.find_one(BankAccount.user.id == customer_oid)
        
        if not account:
            account = await BankAccount.find_one({"user.$id": customer_oid})

        if not account:
            raise HTTPException(status_code=404, detail=f"No pending account found for customer {customer_id}")
        
        if account.status == BankAccountStatus.ACTIVE:
            raise ValueError("Account is already Active.")


        while True:
            new_acc_num = BankingService.generate_unique_number()
            if not await BankAccount.find_one(BankAccount.account_number == new_acc_num):
                break
        

        account.account_number = new_acc_num
        account.status = BankAccountStatus.ACTIVE
        account.approved_by = officer
        account.approved_at = datetime.utcnow()
        await account.save()
        

        customer = await User.get(customer_oid)
        
        if customer:
            if customer.email:
                background_tasks.add_task(
                    EmailService.send_account_approval_email,
                    to_email=customer.email,
                    customer_name=customer.full_name,
                    account_no=new_acc_num,
                    ifsc=account.ifsc_code
                )
            
          
        
        return account
