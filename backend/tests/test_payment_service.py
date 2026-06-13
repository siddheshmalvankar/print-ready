import hmac
import hashlib

from app.core.config import Settings
from app.models.order import PaymentVerifyRequest
from app.services.payment_service import PaymentService


def test_razorpay_signature_verification():
    settings = Settings(razorpay_key_secret="secret")
    message = "order_123|pay_123".encode()
    signature = hmac.new(b"secret", message, hashlib.sha256).hexdigest()
    payload = PaymentVerifyRequest(
        order_id="ord_1",
        razorpay_order_id="order_123",
        razorpay_payment_id="pay_123",
        razorpay_signature=signature,
    )
    assert PaymentService(settings).verify_payment_signature(payload) is True

