from beanie import Document
from datetime import datetime
from typing import Optional
from app.models.enums import LoanStatus, UserRole

class AuditLog(Document):
    action: str
    loan_id: Optional[str] = None
    user_id: str
    officer_id: str
    officer_role: UserRole
    old_status: Optional[LoanStatus] = None
    new_status: LoanStatus
    remarks: Optional[str] = None
    timestamp: datetime = datetime.utcnow()
    
    class Settings:
        name = "audit_logs"

