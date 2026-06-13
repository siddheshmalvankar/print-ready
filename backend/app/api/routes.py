from fastapi import APIRouter

from app.api.v1 import admin, catalog, checkout, search, templates

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(catalog.router, tags=["catalog"])
api_router.include_router(search.router, tags=["search"])
api_router.include_router(templates.router, tags=["templates"])
api_router.include_router(checkout.router, tags=["checkout"])
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])

