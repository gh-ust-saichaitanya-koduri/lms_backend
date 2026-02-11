from pydantic import BaseModel

class CreateOrderRequest(BaseModel):
    loanId: str
    amount: int  # in rupees

class VerifyPaymentRequest(BaseModel):
    loanId: str
    razorpay_order_id: str
    razorpay_payment_id: str
    razorpay_signature: str
    amount: int
