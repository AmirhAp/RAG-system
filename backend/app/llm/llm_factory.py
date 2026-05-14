from functools import lru_cache

from app.core.config import settings
from app.llm.openai_llm import OpenAILLM


@lru_cache
def get_openai_llm() -> OpenAILLM:
    return OpenAILLM(
        api_key=settings.OPENAI_API_KEY,
        model=settings.OPENAI_MODEL,
        base_url=settings.OPENAI_BASE_URL,
        timeout_seconds=settings.OPENAI_TIMEOUT_SECONDS,
    )
