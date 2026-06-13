from pydantic import BaseModel, Field

from app.models.common import LocalizedText, Money, ProductStatus


class Product(BaseModel):
    id: str
    slug: str
    title: LocalizedText
    description: LocalizedText
    language_codes: list[str]
    category_id: str
    template_ids: list[str]
    preview_image: str
    price: Money
    rating: float = Field(default=0, ge=0, le=5)
    review_count: int = 0
    sales_count: int = 0
    status: ProductStatus = ProductStatus.draft
    search_keywords: list[str] = Field(default_factory=list)


class ProductSearchRequest(BaseModel):
    query: str = ""
    language: str | None = None
    category_id: str | None = None
    product_type: str | None = None
    price_max: int | None = None
    sort: str = "popularity"
    limit: int = Field(default=24, ge=1, le=60)

