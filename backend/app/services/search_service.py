from app.models.product import ProductSearchRequest
from app.services.catalog_service import CatalogService


class SearchService:
    def __init__(self, catalog: CatalogService) -> None:
        self.catalog = catalog

    def search(self, request: ProductSearchRequest):
        products = self.catalog.list_products(request)
        suggestions = []
        if request.query:
            query = request.query.casefold()
            for product in products[:8]:
                for keyword in product.search_keywords:
                    if keyword.casefold().startswith(query[:2]):
                        suggestions.append(keyword)
        return {"items": products, "suggestions": sorted(set(suggestions))[:8]}

