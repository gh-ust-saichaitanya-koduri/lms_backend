from datetime import datetime

from fastapi import APIRouter, HTTPException, Request

from app.core.config import settings
from app.models.payments import Payment
from app.models.repayments import Repayment
from app.schemas.payment_schema import CreateOrderRequest, VerifyPaymentRequest
from app.services.razorpay_service import (
    create_order,
    verify_signature,
    verify_webhook_signature,
)


router = APIRouter(prefix="/api/payments", tags=["Payments"])


@router.post("/create-order")
async def create_payment_order(data: CreateOrderRequest):
    order = create_order(data.amount)

    payment = Payment(
        loan_id=data.loanId,
        amount=data.amount,
        method="Razorpay",
        status="PENDING",
        razorpay_order_id=order.get("id"),
    )
    await payment.insert()

    return {
        "success": True,
        "data": {
            "orderId": order.get("id"),
            "amount": data.amount,
            "currency": order.get("currency", "INR"),
            "key": settings.razorpay_key_id,
        },
    }


@router.post("/verify-payment")
async def verify_payment(data: VerifyPaymentRequest):
    is_valid = verify_signature(
        data.razorpay_order_id,
        data.razorpay_payment_id,
        data.razorpay_signature,
    )

    if not is_valid:
        raise HTTPException(status_code=400, detail="Invalid payment signature")

    payment = await Payment.find_one(
        Payment.razorpay_order_id == data.razorpay_order_id
    )
    if not payment:
        payment = Payment(
            loan_id=data.loanId,
            amount=data.amount,
            method="Razorpay",
        )

    payment.razorpay_payment_id = data.razorpay_payment_id
    payment.transaction_id = data.razorpay_payment_id
    payment.status = "SUCCESS"
    payment.payment_date = datetime.utcnow()
    await payment.save()

    next_emi = await Repayment.find(
        {
            "loan_id": data.loanId,
            "status": {"$ne": "PAID"},
        }
    ).sort(Repayment.installment_no).first_or_none()

    if next_emi:
        next_emi.status = "PAID"
        next_emi.paid_amount = data.amount
        next_emi.paid_at = datetime.utcnow()
        await next_emi.save()

    return {
        "success": True,
        "data": {
            "id": str(payment.id),
            "loanId": payment.loan_id,
            "transactionId": payment.transaction_id,
            "razorpayOrderId": payment.razorpay_order_id,
            "razorpayPaymentId": payment.razorpay_payment_id,
            "paymentDate": payment.payment_date.isoformat()
            if payment.payment_date
            else None,
            "amount": payment.amount,
            "paymentMethod": payment.method,
            "status": payment.status.lower(),
            "receiptUrl": payment.receipt_url,
        },
        "message": "Payment verified successfully",
    }


@router.post("/webhook")
async def razorpay_webhook(request: Request):
    signature = request.headers.get("X-Razorpay-Signature")
    if not signature:
        raise HTTPException(status_code=400, detail="Missing signature")

    body = await request.body()
    if not verify_webhook_signature(body, signature):
        raise HTTPException(status_code=400, detail="Invalid webhook signature")

    payload = await request.json()
    event = payload.get("event")
    entity = payload.get("payload", {}).get("payment", {}).get("entity", {})

    order_id = entity.get("order_id")
    payment_id = entity.get("id")
    amount = int(entity.get("amount", 0) / 100)
    status = entity.get("status", "").upper()

    payment = None
    if order_id:
        payment = await Payment.find_one(Payment.razorpay_order_id == order_id)

    if not payment:
        payment = Payment(
            loan_id=entity.get("notes", {}).get("loanId", ""),
            amount=amount,
            method="Razorpay",
        )

    payment.razorpay_order_id = order_id
    payment.razorpay_payment_id = payment_id
    payment.transaction_id = payment_id
    payment.status = "SUCCESS" if status == "CAPTURED" else status
    payment.payment_date = datetime.utcnow()
    await payment.save()

    return {"success": True, "message": f"Webhook processed: {event}"}
