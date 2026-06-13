import json
from functools import lru_cache

import firebase_admin
from firebase_admin import credentials, firestore, storage

from app.core.config import get_settings


@lru_cache
def initialize_firebase() -> firebase_admin.App:
    settings = get_settings()
    if firebase_admin._apps:
        return firebase_admin.get_app()
    if settings.firebase_service_account_json:
        cert = credentials.Certificate(json.loads(settings.firebase_service_account_json))
        return firebase_admin.initialize_app(cert, {
            "projectId": settings.firebase_project_id,
            "storageBucket": settings.firebase_storage_bucket,
        })
    return firebase_admin.initialize_app(options={
        "projectId": settings.firebase_project_id,
        "storageBucket": settings.firebase_storage_bucket,
    })


def get_firestore_client():
    initialize_firebase()
    return firestore.client()


def get_storage_bucket():
    initialize_firebase()
    return storage.bucket()

