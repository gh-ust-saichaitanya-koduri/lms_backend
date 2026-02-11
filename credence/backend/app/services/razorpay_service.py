import hashlib
import hmac
from typing import Any, Dict

import razorpay

from app.core.config import settings


client = razorpay.Client(
    auth=(settings.razorpay_key_id, settings.razorpay_key_secret)
)


def create_order(amount: int) -> Dict[str, Any]:
    order = client.order.create(
        {
            "amount": amount * 100,  # convert to paise
            "currency": "INR",
            "payment_capture": 1,
        }
    )
    return order


def verify_signature(order_id: str, payment_id: str, signature: str) -> bool:
    body = f"{order_id}|{payment_id}"
    expected_signature = hmac.new(
        settings.razorpay_key_secret.encode(),
        body.encode(),
        hashlib.sha256,
    ).hexdigest()

    return expected_signature == signature


def verify_webhook_signature(payload: bytes, signature: str) -> bool:
    expected = hmac.new(
        settings.razorpay_webhook_secret.encode(),
        payload,
        hashlib.sha256,
    ).hexdigest()
    return hmac.compare_digest(expected, signature)
