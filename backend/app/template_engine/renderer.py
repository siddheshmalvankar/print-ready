from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas

from app.models.template import TemplateInput, TemplateLayout, TemplateValidationResult


class TemplateRenderer:
    """Deterministic JSON-driven renderer. It never generates artwork or layout."""

    def validate(self, layout: TemplateLayout, data: TemplateInput) -> TemplateValidationResult:
        errors: dict[str, str] = {}
        warnings: dict[str, str] = {}
        for field in layout.editable_fields:
            value = data.values.get(field.id, field.default_value or "")
            if field.required and not value.strip():
                errors[field.id] = "required"
            if len(value) > field.max_length:
                errors[field.id] = "too_long"
            if len(value) > field.max_length * 0.85:
                warnings[field.id] = "may_need_text_fit"
        return TemplateValidationResult(valid=not errors, errors=errors, warnings=warnings)

    def render_pdf(self, layout: TemplateLayout, data: TemplateInput, watermarked: bool = False) -> bytes:
        result = self.validate(layout, data)
        if not result.valid:
            raise ValueError(result.errors)
        buffer = BytesIO()
        page = canvas.Canvas(buffer, pagesize=(layout.canvas.width, layout.canvas.height))
        self._draw_pdf_background(page, layout)
        for element in layout.text_elements:
            value = data.values.get(element.field_id, "")
            page.setFillColor(HexColor(element.color))
            page.setFont("Helvetica", self._fit_font_size(value, element.font_size, element.min_font_size, element.box.width))
            page.drawCentredString(element.box.x + element.box.width / 2, layout.canvas.height - element.box.y, value)
        if watermarked:
            self._draw_pdf_watermark(page, layout)
        page.save()
        return buffer.getvalue()

    def render_png(self, layout: TemplateLayout, data: TemplateInput, watermarked: bool = False) -> bytes:
        result = self.validate(layout, data)
        if not result.valid:
            raise ValueError(result.errors)
        image = Image.new("RGB", (int(layout.canvas.width), int(layout.canvas.height)), "#ffffff")
        draw = ImageDraw.Draw(image)
        for element in layout.text_elements:
            value = data.values.get(element.field_id, "")
            font_size = self._fit_font_size(value, element.font_size, element.min_font_size, element.box.width)
            font = ImageFont.load_default(size=font_size)
            draw.multiline_text((element.box.x, element.box.y), value, fill=element.color, font=font, align=element.align.value)
        if watermarked:
            draw.text((layout.canvas.width * 0.15, layout.canvas.height * 0.45), layout.watermark.text, fill=(160, 160, 160))
        buffer = BytesIO()
        image.save(buffer, format="PNG", optimize=True)
        return buffer.getvalue()

    def _draw_pdf_background(self, page: canvas.Canvas, layout: TemplateLayout) -> None:
        asset = Path(layout.background_asset)
        if asset.exists():
            page.drawImage(str(asset), 0, 0, width=layout.canvas.width, height=layout.canvas.height)
        else:
            page.setFillColorRGB(1, 1, 1)
            page.rect(0, 0, layout.canvas.width, layout.canvas.height, stroke=0, fill=1)

    def _draw_pdf_watermark(self, page: canvas.Canvas, layout: TemplateLayout) -> None:
        page.saveState()
        page.setFillColorRGB(0.5, 0.5, 0.5, alpha=layout.watermark.opacity)
        page.setFont("Helvetica-Bold", 34)
        page.translate(layout.canvas.width / 2, layout.canvas.height / 2)
        page.rotate(layout.watermark.rotation)
        page.drawCentredString(0, 0, layout.watermark.text)
        page.restoreState()

    def _fit_font_size(self, text: str, preferred: int, minimum: int, width: float) -> int:
        if not text:
            return preferred
        estimated = len(text) * preferred * 0.52
        if estimated <= width:
            return preferred
        return max(minimum, int(preferred * width / estimated))

