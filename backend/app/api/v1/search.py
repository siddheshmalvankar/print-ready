from fastapi import APIRouter, Depends

from app.api.deps import get_search_service
from app.models.product import ProductSearchRequest
from app.services.search_service import SearchService

router = APIRouter()


@router.post("/search")
def search_products(request: ProductSearchRequest, service: SearchService = Depends(get_search_service)):
    return service.search(request)

