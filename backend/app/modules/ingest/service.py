import json
from pathlib import Path
from uuid import uuid4

from app.core.config import settings
from app.modules.ingest.repository import IngestRepository
from app.modules.ingest.schema import (
    NotifyUploadCompleteResponse,
    RequestUploadUrlResponse,
)
from app.rabbitmq.rabbitmq_queue import RabbitMQQueue


class IngestService:
    def __init__(self, repository: IngestRepository, queue: RabbitMQQueue) -> None:
        self._repository = repository
        self._queue = queue

    def request_upload_url(self, file_name: str, folder: str) -> RequestUploadUrlResponse:
        safe_name = Path(file_name).name
        object_key = f"{folder.strip('/')}/{uuid4()}-{safe_name}"
        expires_in_seconds = settings.MINIO_PRESIGNED_UPLOAD_EXPIRES_IN_SECONDS

        upload_url = self._repository.create_presigned_upload_url(
            object_key=object_key,
            expires_in_seconds=expires_in_seconds,
        )

        return RequestUploadUrlResponse(
            bucket_name=self._repository.bucket_name,
            object_key=object_key,
            upload_url=upload_url,
            expires_in_seconds=expires_in_seconds,
        )

    def notify_upload_complete(self, object_key: str) -> NotifyUploadCompleteResponse | None:
        metadata = self._repository.get_object_metadata(object_key)
        if metadata is None:
            return None

        queue_message = {
            "object_key": object_key,
            "size": metadata["size"],
            "etag": metadata["etag"],
        }
        self._queue.publish_message(json.dumps(queue_message))

        return NotifyUploadCompleteResponse(
            object_key=object_key,
            uploaded=True,
            size=metadata["size"],
            etag=metadata["etag"],
        )
