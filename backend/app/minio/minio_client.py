from datetime import timedelta

from minio import Minio
from minio.error import S3Error


class MinioObjectStorage:
    def __init__(self, client: Minio, bucket_name: str) -> None:
        self._client = client
        self._bucket_name = bucket_name

    @property
    def bucket_name(self) -> str:
        return self._bucket_name

    def ensure_bucket_exists(self) -> None:
        if not self._client.bucket_exists(self._bucket_name):
            self._client.make_bucket(self._bucket_name)

    def create_presigned_upload_url(self, object_key: str, expires_in_seconds: int) -> str:
        return self._client.presigned_put_object(
            self._bucket_name,
            object_key,
            expires=timedelta(seconds=expires_in_seconds),
        )

    def get_object_metadata(self, object_key: str) -> dict | None:
        try:
            stat = self._client.stat_object(self._bucket_name, object_key)
        except S3Error as exc:
            if exc.code == "NoSuchKey":
                return None
            raise

        return {
            "etag": stat.etag,
            "size": stat.size,
            "last_modified": stat.last_modified,
            "content_type": stat.content_type,
        }
from minio import Minio

from app.core.config import settings


def get_minio_client() -> Minio:
    return Minio(
        endpoint=settings.MINIO_ENDPOINT,
        access_key=settings.MINIO_ACCESS_KEY,
        secret_key=settings.MINIO_SECRET_KEY,
        secure=settings.MINIO_SECURE,
    )
