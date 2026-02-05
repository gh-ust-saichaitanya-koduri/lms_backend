from pydantic import BaseModel
from typing import Optional


class OpsDecisionRequest(BaseModel):
    approved: bool
    remarks: Optional[str] = None

from pydantic import BaseModel, Field

class AssignBankAccountRequest(BaseModel):
    officer_id: str = Field(..., example="69847cc22598f29fa8bddac2")
    customer_id: str = Field(..., example="69844451c538a72007fa87bd")
