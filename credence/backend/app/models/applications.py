from beanie import Document, Link
from decimal import Decimal
from datetime import datetime, timezone
from typing import Optional
from .users import User, InternalUser
from .enums import LoanStatus, LoanType

class Application(Document):
    customer: Link[User]
    loan_type: str
    amount: Decimal
    status: LoanStatus = LoanStatus.SUBMITTED
    reviewed_by: Optional[Link[InternalUser]] = None
    created_at: datetime = datetime.now(timezone.utc) 
    class Settings:
        name = "applications"

class KYCDocument(Document):
    application: Link[Application]
    doc_type: str
    file_url: str
    verification_status: str = "PENDING"
    class Settings:
        name = "kyc_documents"

class BankAccount(Document):
    user: Link[User]
    account_number: str
    ifsc_code: str
    class Settings:
        name = "bank_accounts"

