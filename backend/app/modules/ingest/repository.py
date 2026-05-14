from app.minio.minio_client import MinioObjectStorage


class IngestRepository:
    def __init__(self, storage: MinioObjectStorage) -> None:
        self._storage = storage

    @property
    def bucket_name(self) -> str:
        return self._storage.bucket_name

    def create_presigned_upload_url(self, object_key: str, expires_in_seconds: int) -> str:
        return self._storage.create_presigned_upload_url(
            object_key=object_key,
            expires_in_seconds=expires_in_seconds,
        )

    def get_object_metadata(self, object_key: str) -> dict | None:
        return self._storage.get_object_metadata(object_key)
