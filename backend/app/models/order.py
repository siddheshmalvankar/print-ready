from enum import StrEnum
from pydantic import BaseModel, EmailStr, Field

from app.models.common import Money


class OrderStatus(StrEnum):
    created = "created"
    payment_pending = "payment_pending"
    paid = "paid"
    generating = "generating"
    ready = "ready"
    failed = "failed"
    refunded = "refunded"


class CheckoutCreateRequest(BaseModel):
    email: EmailStr
    product_id: str
    template_id: str
    language: str
    custom_values: dict[str, str]


class CheckoutCreateResponse(BaseModel):
    order_id: str
    razorpay_order_id: str
    amount: Money
    key_id: str | None


class PaymentVerifyRequest(BaseModel):
    order_id: str
    razorpay_order_id: str
    razorpay_payment_id: str
    razorpay_signature: str


class GeneratedFile(BaseModel):
    format: str
    url: str
    expires_at: str | None = None


class OrderPublic(BaseModel):
    id: str
    email: EmailStr
    status: OrderStatus
    product_id: str
    template_id: str
    amount: Money
    files: list[GeneratedFile] = Field(default_factory=list)

