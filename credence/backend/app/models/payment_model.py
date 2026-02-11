from datetime import datetime

def payment_document(
    user_id: str,
    loan_id: str,
    amount: int,
    method: str,
    razorpay_payment_id: str,
    razorpay_order_id: str,
    status: str
):
    return {
        "userId": user_id,
        "loanId": loan_id,
        "amount": amount,
        "method": method,
        "razorpayPaymentId": razorpay_payment_id,
        "razorpayOrderId": razorpay_order_id,
        "status": status,
        "createdAt": datetime.utcnow()
    }
