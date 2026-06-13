from fastapi import APIRouter, Depends, HTTPException

from app.api.deps import get_renderer, get_repo
from app.models.template import TemplateInput, TemplateLayout
from app.repositories.firestore_repository import FirestoreRepository
from app.template_engine.renderer import TemplateRenderer

router = APIRouter()


@router.post("/templates/{template_id}/validate")
def validate_template(template_id: str, payload: TemplateInput, repo: FirestoreRepository = Depends(get_repo), renderer: TemplateRenderer = Depends(get_renderer)):
    layout = _get_layout(repo, template_id)
    return renderer.validate(layout, payload)


@router.post("/templates/{template_id}/preview")
def preview_template(template_id: str, payload: TemplateInput, repo: FirestoreRepository = Depends(get_repo), renderer: TemplateRenderer = Depends(get_renderer)):
    layout = _get_layout(repo, template_id)
    result = renderer.validate(layout, payload)
    if not result.valid:
        raise HTTPException(status_code=422, detail=result.errors)
    return {"preview_url": f"/api/v1/templates/{template_id}/preview-image?watermarked=true", "warnings": result.warnings}


def _get_layout(repo: FirestoreRepository, template_id: str) -> TemplateLayout:
    record = repo.get_document("templates", template_id)
    if not record:
        raise HTTPException(status_code=404, detail="template_not_found")
    return TemplateLayout.model_validate(record)

