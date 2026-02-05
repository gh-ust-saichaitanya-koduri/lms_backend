from pydantic import BaseModel
from typing import Optional


class OpsDecisionRequest(BaseModel):
    approved: bool
    remarks: Optional[str] = None
