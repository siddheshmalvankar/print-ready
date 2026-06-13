from app.models.product import Product, ProductSearchRequest
from app.repositories.firestore_repository import FirestoreRepository


class CatalogService:
    def __init__(self, repo: FirestoreRepository) -> None:
        self.repo = repo

    def list_products(self, request: ProductSearchRequest) -> list[Product]:
        records = self.repo.list_documents("products", request.limit)
        products = [Product.model_validate(record) for record in records if record.get("status") == "published"]
        if request.language:
            products = [p for p in products if request.language in p.language_codes]
        if request.category_id:
            products = [p for p in products if p.category_id == request.category_id]
        if request.query:
            q = request.query.casefold()
            products = [p for p in products if q in " ".join(p.search_keywords).casefold() or q in p.slug]
        if request.sort == "newest":
            return list(reversed(products))
        if request.sort == "price":
            return sorted(products, key=lambda item: item.price.amount)
        return sorted(products, key=lambda item: (item.sales_count, item.rating), reverse=True)

    def get_product_by_slug(self, slug: str) -> Product | None:
        record = self.repo.get_by_field("products", "slug", slug)
        return Product.model_validate(record) if record else None

