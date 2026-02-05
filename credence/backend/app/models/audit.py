from beanie import Document
from datetime import datetime, timezone

class AuditLog(Document):
    actor_id: str
    action: str
    target_id: str
    timestamp: datetime = datetime.now(timezone.utc) 
    class Settings:
        name = "audit_logs"

