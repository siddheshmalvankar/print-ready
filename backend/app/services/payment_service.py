import hmac
import hashlib
from uuid import uuid4

from app.core.config import Settings
from app.models.common import Money
from app.models.order import PaymentVerifyRequest


class PaymentService:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def create_razorpay_order(self, amount: Money) -> dict[str, str | int]:
        if self.settings.enable_fake_integrations:
            return {"id": f"order_fake_{uuid4().hex[:12]}", "amount": amount.amount, "currency": amount.currency}
        raise NotImplementedError("Wire Razorpay SDK/client in production deployment.")

    def verify_payment_signature(self, payload: PaymentVerifyRequest) -> bool:
        secret = self.settings.razorpay_key_secret or "local-secret"
        message = f"{payload.razorpay_order_id}|{payload.razorpay_payment_id}".encode()
        digest = hmac.new(secret.encode(), message, hashlib.sha256).hexdigest()
        return hmac.compare_digest(digest, payload.razorpay_signature)

    def verify_webhook_signature(self, body: bytes, signature: str) -> bool:
        secret = self.settings.razorpay_webhook_secret or "local-webhook-secret"
        digest = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
        return hmac.compare_digest(digest, signature)

