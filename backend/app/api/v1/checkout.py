from fastapi import APIRouter, Depends, Header, HTTPException, Request

from app.api.deps import get_order_service, get_repo
from app.core.config import get_settings
from app.models.common import Money
from app.models.order import CheckoutCreateRequest, CheckoutCreateResponse, PaymentVerifyRequest
from app.models.template import TemplateLayout
from app.repositories.firestore_repository import FirestoreRepository
from app.services.order_service import OrderService
from app.services.payment_service import PaymentService

router = APIRouter()


@router.post("/checkout/create", response_model=CheckoutCreateResponse)
def create_checkout(payload: CheckoutCreateRequest, service: OrderService = Depends(get_order_service), repo: FirestoreRepository = Depends(get_repo)):
    product = repo.get_document("products", payload.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="product_not_found")
    amount = Money.model_validate(product["price"])
    return service.create_checkout(payload, amount)


@router.post("/payments/razorpay/verify")
async def verify_payment(payload: PaymentVerifyRequest, service: OrderService = Depends(get_order_service)):
    if not await service.verify_payment(payload):
        raise HTTPException(status_code=400, detail="invalid_payment_signature")
    return {"verified": True}


@router.post("/payments/razorpay/webhook")
async def razorpay_webhook(request: Request, x_razorpay_signature: str | None = Header(default=None)):
    body = await request.body()
    if not PaymentService(get_settings()).verify_webhook_signature(body, x_razorpay_signature or ""):
        raise HTTPException(status_code=400, detail="invalid_webhook_signature")
    return {"ok": True}


@router.post("/orders/{order_id}/generate")
async def generate_order(order_id: str, service: OrderService = Depends(get_order_service), repo: FirestoreRepository = Depends(get_repo)):
    order = repo.get_document("orders", order_id)
    if not order:
        raise HTTPException(status_code=404, detail="order_not_found")
    template = repo.get_document("templates", order["template_id"])
    if not template:
        raise HTTPException(status_code=404, detail="template_not_found")
    return await service.generate_files(order_id, TemplateLayout.model_validate(template))


@router.get("/orders/lookup")
def lookup_order(email: str, order_id: str, repo: FirestoreRepository = Depends(get_repo)):
    order = repo.get_document("orders", order_id)
    if not order or order.get("email") != email:
        raise HTTPException(status_code=404, detail="order_not_found")
    return order

