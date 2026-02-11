from datetime import datetime
from typing import Optional

from beanie import Document


class Payment(Document):
    loan_id: str
    user_id: Optional[str] = None
    amount: int
    method: str = "Razorpay"
    status: str = "PENDING"

    transaction_id: Optional[str] = None
    razorpay_order_id: Optional[str] = None
    razorpay_payment_id: Optional[str] = None
    receipt_url: Optional[str] = None

    payment_date: Optional[datetime] = None
    created_at: datetime = datetime.utcnow()

    class Settings:
        name = "payments"
