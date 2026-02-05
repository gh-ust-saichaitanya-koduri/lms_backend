from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.models.loans import Loan
from app.models.users import User, InternalUser
from app.models.applications import Application, KYCDocument, BankAccount
from app.models.finance import Repayment, CollectionException, CreditDecisionLog
from app.models.audit import AuditLog

async def init_db():

    client = AsyncIOMotorClient("mongodb://localhost:27017")
    
    await init_beanie(
        database=client.loan_system_db,
        document_models=[
            User, 
            InternalUser,
            Application, 
            KYCDocument, 
            BankAccount,
            Repayment, 
            CollectionException, 
            CreditDecisionLog,
            AuditLog,
            Loan
        ],
        allow_index_dropping=True
    )

    
