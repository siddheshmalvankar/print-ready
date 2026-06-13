from uuid import uuid4

from app.models.common import Money
from app.models.order import CheckoutCreateRequest, CheckoutCreateResponse, GeneratedFile, OrderPublic, OrderStatus, PaymentVerifyRequest
from app.models.template import TemplateInput, TemplateLayout
from app.repositories.firestore_repository import FirestoreRepository
from app.services.email_service import EmailService
from app.services.payment_service import PaymentService
from app.template_engine.renderer import TemplateRenderer


class OrderService:
    def __init__(self, repo: FirestoreRepository, payments: PaymentService, email: EmailService, renderer: TemplateRenderer) -> None:
        self.repo = repo
        self.payments = payments
        self.email = email
        self.renderer = renderer

    def create_checkout(self, request: CheckoutCreateRequest, amount: Money) -> CheckoutCreateResponse:
        order_id = f"ord_{uuid4().hex[:16]}"
        razorpay_order = self.payments.create_razorpay_order(amount)
        self.repo.upsert_document("orders", order_id, {
            "id": order_id,
            "email": request.email,
            "status": OrderStatus.payment_pending,
            "product_id": request.product_id,
            "template_id": request.template_id,
            "language": request.language,
            "custom_values": request.custom_values,
            "amount": amount.model_dump(),
            "razorpay_order_id": razorpay_order["id"],
            "files": [],
        })
        return CheckoutCreateResponse(
            order_id=order_id,
            razorpay_order_id=str(razorpay_order["id"]),
            amount=amount,
            key_id=self.payments.settings.razorpay_key_id,
        )

    async def verify_payment(self, payload: PaymentVerifyRequest) -> bool:
        is_valid = self.payments.verify_payment_signature(payload)
        if is_valid:
            order = self.repo.get_document("orders", payload.order_id)
            if order:
                order["status"] = OrderStatus.paid
                self.repo.upsert_document("orders", payload.order_id, order)
        return is_valid

    async def generate_files(self, order_id: str, layout: TemplateLayout) -> OrderPublic:
        order = self.repo.get_document("orders", order_id)
        if not order:
            raise LookupError("order_not_found")
        data = TemplateInput(values=order["custom_values"])
        self.renderer.render_pdf(layout, data, watermarked=False)
        self.renderer.render_png(layout, data, watermarked=False)
        files = [
            GeneratedFile(format="pdf", url=f"https://storage.example/{order_id}/final.pdf"),
            GeneratedFile(format="png", url=f"https://storage.example/{order_id}/final.png"),
        ]
        public = OrderPublic(
            id=order_id,
            email=order["email"],
            status=OrderStatus.ready,
            product_id=order["product_id"],
            template_id=order["template_id"],
            amount=Money.model_validate(order["amount"]),
            files=files,
        )
        self.repo.upsert_document("orders", order_id, public.model_dump())
        await self.email.send_product_ready(public)
        return public

