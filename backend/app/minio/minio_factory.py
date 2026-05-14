from functools import lru_cache

from minio import Minio

from app.core.config import settings
from app.minio.minio_client import MinioObjectStorage


@lru_cache
def get_minio_client() -> Minio:
    return Minio(
        endpoint=settings.MINIO_ENDPOINT,
        access_key=settings.MINIO_ACCESS_KEY,
        secret_key=settings.MINIO_SECRET_KEY,
        secure=settings.MINIO_SECURE,
        region=settings.MINIO_REGION,
    )


@lru_cache
def get_minio_storage() -> MinioObjectStorage:
    storage = MinioObjectStorage(
        client=get_minio_client(),
        bucket_name=settings.MINIO_BUCKET_NAME,
    )
    storage.ensure_bucket_exists()
    return storage
