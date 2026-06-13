from fastapi import APIRouter, Depends, HTTPException

from app.api.deps import get_catalog_service, get_repo
from app.models.product import Product, ProductSearchRequest
from app.repositories.firestore_repository import FirestoreRepository
from app.services.catalog_service import CatalogService

router = APIRouter()


@router.get("/languages")
def list_languages(repo: FirestoreRepository = Depends(get_repo)):
    return repo.list_documents("languages")


@router.get("/categories")
def list_categories(repo: FirestoreRepository = Depends(get_repo)):
    return repo.list_documents("categories")


@router.get("/products", response_model=list[Product])
def list_products(language: str | None = None, category_id: str | None = None, service: CatalogService = Depends(get_catalog_service)):
    return service.list_products(ProductSearchRequest(language=language, category_id=category_id))


@router.get("/products/{slug}", response_model=Product)
def get_product(slug: str, service: CatalogService = Depends(get_catalog_service)):
    product = service.get_product_by_slug(slug)
    if not product:
        raise HTTPException(status_code=404, detail="product_not_found")
    return product

