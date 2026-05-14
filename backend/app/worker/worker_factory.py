from functools import lru_cache

from app.minio.minio_factory import get_minio_client
from app.qdrant.qdrant_factory import get_qdrant_client
from app.rabbitmq.rabbitmq_factory import get_rabbitmq_queue
from app.worker.vector_worker import VectorIngestWorker


@lru_cache
def get_vector_ingest_worker() -> VectorIngestWorker:
    return VectorIngestWorker(
        queue=get_rabbitmq_queue(),
        minio_client=get_minio_client(),
        qdrant_client=get_qdrant_client(),
    )
