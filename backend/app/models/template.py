from enum import StrEnum
from typing import Any, Literal
from pydantic import BaseModel, Field


class OutputFormat(StrEnum):
    pdf = "pdf"
    png = "png"
    jpg = "jpg"


class TextAlign(StrEnum):
    left = "left"
    center = "center"
    right = "right"


class Box(BaseModel):
    x: float
    y: float
    width: float
    height: float


class FontDefinition(BaseModel):
    family: str
    source: str
    weight: int = 400
    language_codes: list[str] = Field(default_factory=list)


class EditableField(BaseModel):
    id: str
    label_key: str
    kind: Literal["text", "date", "image"] = "text"
    required: bool = True
    max_length: int = 120
    validation_regex: str | None = None
    default_value: str | None = None


class TextElement(BaseModel):
    field_id: str
    box: Box
    font_family: str
    font_size: int
    min_font_size: int = 10
    color: str = "#111111"
    align: TextAlign = TextAlign.center
    line_height: float = 1.15


class Watermark(BaseModel):
    text: str = "PrintReady Preview"
    opacity: float = Field(default=0.18, ge=0, le=1)
    rotation: float = -30
    repeat: bool = True


class TemplateLayout(BaseModel):
    template_id: str
    product_id: str
    name: str
    version: int = 1
    language: str
    category_id: str
    canvas: Box
    background_asset: str
    preview_asset: str | None = None
    fonts: list[FontDefinition]
    editable_fields: list[EditableField]
    text_elements: list[TextElement]
    output_formats: list[OutputFormat] = [OutputFormat.pdf, OutputFormat.png]
    watermark: Watermark = Field(default_factory=Watermark)
    price: dict[str, Any] | None = None
    status: str = "draft"


class TemplateInput(BaseModel):
    values: dict[str, str]


class TemplateValidationResult(BaseModel):
    valid: bool
    errors: dict[str, str] = Field(default_factory=dict)
    warnings: dict[str, str] = Field(default_factory=dict)

