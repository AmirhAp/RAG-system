from functools import lru_cache

from app.core.config import settings
from app.qdrant.qdrant_client import QdrantClient


@lru_cache
def get_qdrant_client() -> QdrantClient:
    return QdrantClient(
        base_url=settings.QDRANT_URL,
        collection_name=settings.QDRANT_COLLECTION_NAME,
        api_key=settings.QDRANT_API_KEY,
        timeout_seconds=settings.QDRANT_TIMEOUT_SECONDS,
    )
