from typing import Any

from google.cloud.firestore_v1 import Query

from app.core.config import get_settings
from app.repositories.seed_data import CATEGORIES, LANGUAGES, PRODUCTS, TEMPLATES


class InMemoryStore:
    def __init__(self) -> None:
        self.collections: dict[str, dict[str, dict[str, Any]]] = {}

    def collection(self, name: str) -> dict[str, dict[str, Any]]:
        return self.collections.setdefault(name, {})


_memory_store = InMemoryStore()
_memory_store.collections.update({
    "products": PRODUCTS,
    "categories": CATEGORIES,
    "languages": LANGUAGES,
    "templates": TEMPLATES,
})


class FirestoreRepository:
    """Small repository wrapper that can run against Firestore or local memory."""

    def __init__(self, db: Any | None = None) -> None:
        self.settings = get_settings()
        self.db = db

    def list_documents(self, collection: str, limit: int = 50) -> list[dict[str, Any]]:
        if self.settings.enable_fake_integrations or self.db is None:
            return list(_memory_store.collection(collection).values())[:limit]
        docs = self.db.collection(collection).limit(limit).stream()
        return [doc.to_dict() | {"id": doc.id} for doc in docs]

    def get_document(self, collection: str, document_id: str) -> dict[str, Any] | None:
        if self.settings.enable_fake_integrations or self.db is None:
            return _memory_store.collection(collection).get(document_id)
        doc = self.db.collection(collection).document(document_id).get()
        return (doc.to_dict() | {"id": doc.id}) if doc.exists else None

    def get_by_field(self, collection: str, field: str, value: Any) -> dict[str, Any] | None:
        if self.settings.enable_fake_integrations or self.db is None:
            for item in _memory_store.collection(collection).values():
                if item.get(field) == value:
                    return item
            return None
        query: Query = self.db.collection(collection).where(field, "==", value).limit(1)
        for doc in query.stream():
            return doc.to_dict() | {"id": doc.id}
        return None

    def upsert_document(self, collection: str, document_id: str, payload: dict[str, Any]) -> dict[str, Any]:
        record = payload | {"id": document_id}
        if self.settings.enable_fake_integrations or self.db is None:
            _memory_store.collection(collection)[document_id] = record
            return record
        self.db.collection(collection).document(document_id).set(payload, merge=True)
        return record
