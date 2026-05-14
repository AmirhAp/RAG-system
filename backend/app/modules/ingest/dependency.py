from app.minio.minio_factory import get_minio_storage
from app.modules.ingest.repository import IngestRepository
from app.modules.ingest.service import IngestService
from app.rabbitmq.rabbitmq_factory import get_rabbitmq_queue


def get_ingest_repository() -> IngestRepository:
    return IngestRepository(storage=get_minio_storage())


def get_ingest_service() -> IngestService:
    return IngestService(
        repository=get_ingest_repository(),
        queue=get_rabbitmq_queue(),
    )
