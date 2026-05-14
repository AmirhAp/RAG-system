import json
from typing import Any
from urllib.request import Request, urlopen
from uuid import uuid4

from minio import Minio
from sentence_transformers import SentenceTransformer

from app.core.config import settings
from app.qdrant.qdrant_client import QdrantClient
from app.rabbitmq.rabbitmq_queue import RabbitMQQueue


class VectorIngestWorker:
    def __init__(
        self,
        queue: RabbitMQQueue,
        minio_client: Minio,
        qdrant_client: QdrantClient,
        model_name: str = "sentence-transformers/all-MiniLM-L6-v2",
    ) -> None:
        self._queue = queue
        self._minio_client = minio_client
        self._qdrant_client = qdrant_client
        self._model = SentenceTransformer(model_name)

    def run(self) -> None:
        self._ensure_collection()
        self._queue.consume_messages(self._handle_message)

    def _handle_message(self, channel: Any, method: Any, _properties: Any, body: bytes) -> None:
        try:
            payload = json.loads(body.decode("utf-8"))
            object_key = payload["object_key"]

            text = self._read_text_from_minio(object_key)
            chunks = self._chunk_text(text)
            if not chunks:
                channel.basic_ack(delivery_tag=method.delivery_tag)
                return

            vectors = self._model.encode(chunks).tolist()
            points = []
            for index, (chunk, vector) in enumerate(zip(chunks, vectors, strict=True)):
                points.append(
                    {
                        "id": str(uuid4()),
                        "vector": vector,
                        "payload": {
                            "object_key": object_key,
                            "chunk_index": index,
                            "text": chunk,
                        },
                    }
                )

            self._upsert_points(points)
            channel.basic_ack(delivery_tag=method.delivery_tag)
        except Exception as exc:
            print(f"Worker failed to process message: {exc}")
            channel.basic_nack(delivery_tag=method.delivery_tag, requeue=False)

    def _read_text_from_minio(self, object_key: str) -> str:
        response = self._minio_client.get_object(
            settings.MINIO_BUCKET_NAME,
            object_key,
        )
        try:
            return response.read().decode("utf-8", errors="ignore")
        finally:
            response.close()
            response.release_conn()

    @staticmethod
    def _chunk_text(text: str, chunk_size: int = 1000, overlap: int = 150) -> list[str]:
        normalized = text.strip()
        if not normalized:
            return []

        chunks: list[str] = []
        start = 0
        while start < len(normalized):
            end = min(start + chunk_size, len(normalized))
            chunk = normalized[start:end].strip()
            if chunk:
                chunks.append(chunk)
            if end == len(normalized):
                break
            start = max(end - overlap, 0)
        return chunks

    def _ensure_collection(self) -> None:
        if self._qdrant_client.collection_exists():
            return

        vector_size = self._model.get_sentence_embedding_dimension()
        self._qdrant_client.create_collection(vector_size=vector_size, distance="Cosine")

    def _upsert_points(self, points: list[dict[str, Any]]) -> None:
        payload = {"points": points}
        request = Request(
            url=f"{settings.QDRANT_URL.rstrip('/')}/collections/{self._qdrant_client.collection_name}/points?wait=true",
            data=json.dumps(payload).encode("utf-8"),
            headers=self._qdrant_headers(),
            method="PUT",
        )
        with urlopen(request, timeout=settings.QDRANT_TIMEOUT_SECONDS):
            pass

    @staticmethod
    def _qdrant_headers() -> dict[str, str]:
        headers = {"Content-Type": "application/json"}
        if settings.QDRANT_API_KEY:
            headers["api-key"] = settings.QDRANT_API_KEY
        return headers
