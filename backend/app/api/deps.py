from app.core.config import get_settings
from app.repositories.firestore_repository import FirestoreRepository
from app.services.catalog_service import CatalogService
from app.services.email_service import EmailService
from app.services.order_service import OrderService
from app.services.payment_service import PaymentService
from app.services.search_service import SearchService
from app.template_engine.renderer import TemplateRenderer


def get_repo() -> FirestoreRepository:
    return FirestoreRepository()


def get_catalog_service() -> CatalogService:
    return CatalogService(get_repo())


def get_search_service() -> SearchService:
    return SearchService(get_catalog_service())


def get_order_service() -> OrderService:
    settings = get_settings()
    return OrderService(get_repo(), PaymentService(settings), EmailService(settings), TemplateRenderer())


def get_renderer() -> TemplateRenderer:
    return TemplateRenderer()

