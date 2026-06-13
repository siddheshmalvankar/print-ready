from datetime import datetime
from enum import StrEnum
from pydantic import BaseModel, Field


class Money(BaseModel):
    currency: str = "INR"
    amount: int = Field(ge=0, description="Minor currency units, e.g. paise")


class LocalizedText(BaseModel):
    en: str
    mr: str | None = None
    hi: str | None = None
    ta: str | None = None
    te: str | None = None
    kn: str | None = None


class ProductStatus(StrEnum):
    draft = "draft"
    published = "published"
    archived = "archived"


class Timestamped(BaseModel):
    created_at: datetime | None = None
    updated_at: datetime | None = None

