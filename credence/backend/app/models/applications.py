from datetime import datetime, timezone
from typing import Optional, List
from beanie import Document, Link, Indexed
from pydantic import Field
from app.models.users import User, InternalUser
from app.models.enums import BankAccountStatus, LoanStatus, KYCStatus, LoanType
from decimal import Decimal

class BankAccount(Document):
    user: Link[User]
    account_number: Optional[Indexed(str, unique=True)] = None 
    ifsc_code: str = "BANK0001234"
    status: BankAccountStatus = BankAccountStatus.PENDING
    approved_by: Optional[Link[InternalUser]] = None
    approved_at: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "bank_accounts"


class KYCDocument(Document):
    user: Link[User]
    pan_card_url: str
    aadhar_card_url: str
    status: KYCStatus = KYCStatus.PENDING
    verified_by: Optional[Link[InternalUser]] = None
    rejection_reason: Optional[str] = None
    uploaded_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "kyc_documents"


class Application(Document):
    user: Link[User]
    loan_type: str
    amount: float
    tenure_months: int
    interest_rate: float
    status: LoanStatus = LoanStatus.SUBMITTED
    
    assigned_officer: Optional[Link[InternalUser]] = None
    verifier_notes: Optional[str] = None
    
    approved_by: Optional[Link[InternalUser]] = None    
    rejection_reason: Optional[str] = None
    
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "loan_applications"
