from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie

from app.core.config import settings

from app.models.users import User, InternalUser
from app.models.applications import Application, KYCDocument, BankAccount
from app.models.loan_applications import LoanApplication
from app.models.loans import Loan
from app.models.finance import Repayment, CollectionException, CreditDecisionLog
from app.models.audit import AuditLog
from app.models.documents import DocumentUpload  # ADD THIS LINE




async def init_db():

    client = AsyncIOMotorClient(settings.MONGODB_URL)

    await init_beanie(
        database=client[settings.DATABASE_NAME],
        document_models=[
            # Users
            User,
            InternalUser,

            # Customer onboarding
            Application,
            KYCDocument,
            BankAccount,

            # Loans
            Loan,
            LoanApplication,

            # Finance
            Repayment,
            CollectionException,
            CreditDecisionLog,

            # Audit
            AuditLog,

            DocumentUpload  # ADD THIS LINE

        
        ],
        allow_index_dropping=True,  # OK for development
    )