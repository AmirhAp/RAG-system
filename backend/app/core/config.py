from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


ROOT_DIR = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(ROOT_DIR / ".env"),
        env_file_encoding="utf-8",
        case_sensitive=True,
    )

    APP_ENV: str
    APP_PORT: int

    MINIO_ENDPOINT: str
    MINIO_ACCESS_KEY: str
    MINIO_SECRET_KEY: str
    MINIO_BUCKET: str
    MINIO_SECURE: bool

    RABBITMQ_URL: str
    RABBITMQ_QUEUE: str

    QDRANT_URL: str
    QDRANT_API_KEY: str
    QDRANT_COLLECTION: str

    OPENAI_API_KEY: str
    OPENAI_EMBEDDING_MODEL: str
    OPENAI_CHAT_MODEL: str

    TOP_K: int


settings = Settings()
