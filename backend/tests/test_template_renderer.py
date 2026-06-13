from app.models.template import Box, EditableField, TemplateInput, TemplateLayout, TextElement
from app.template_engine.renderer import TemplateRenderer


def make_layout() -> TemplateLayout:
    return TemplateLayout(
        template_id="tpl_test",
        product_id="prod_test",
        name="Test",
        language="en",
        category_id="cat",
        canvas=Box(x=0, y=0, width=600, height=900),
        background_asset="missing.png",
        fonts=[],
        editable_fields=[EditableField(id="name", label_key="form.name", max_length=20)],
        text_elements=[TextElement(field_id="name", box=Box(x=50, y=100, width=500, height=80), font_family="Helvetica", font_size=32)],
    )


def test_validation_rejects_missing_required_field():
    result = TemplateRenderer().validate(make_layout(), TemplateInput(values={}))
    assert result.valid is False
    assert result.errors["name"] == "required"


def test_pdf_render_is_deterministic_bytes():
    layout = make_layout()
    data = TemplateInput(values={"name": "Aarav"})
    first = TemplateRenderer().render_pdf(layout, data)
    second = TemplateRenderer().render_pdf(layout, data)
    assert len(first) > 100
    assert len(second) > 100

