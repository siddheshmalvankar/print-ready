from fastapi import APIRouter, Depends

from app.repositories.firestore_repository import FirestoreRepository
from app.api.deps import get_repo
from app.security.auth import Principal, require_admin

router = APIRouter(dependencies=[Depends(require_admin)])


@router.get("/dashboard")
def dashboard(repo: FirestoreRepository = Depends(get_repo), _: Principal = Depends(require_admin)):
    orders = repo.list_documents("orders", 500)
    revenue = sum(order.get("amount", {}).get("amount", 0) for order in orders if order.get("status") in {"paid", "ready"})
    return {"orders": len(orders), "revenue_paise": revenue, "conversion_rate": 0.0}


@router.post("/products")
def upsert_product(payload: dict, repo: FirestoreRepository = Depends(get_repo)):
    return repo.upsert_document("products", payload["id"], payload)


@router.post("/templates")
def upsert_template(payload: dict, repo: FirestoreRepository = Depends(get_repo)):
    return repo.upsert_document("templates", payload["template_id"], payload)


@router.get("/orders")
def list_orders(repo: FirestoreRepository = Depends(get_repo)):
    return repo.list_documents("orders", 100)


@router.get("/audit-logs")
def list_audit_logs(repo: FirestoreRepository = Depends(get_repo)):
    return repo.list_documents("auditLogs", 100)

