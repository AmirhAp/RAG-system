from functools import lru_cache

from app.core.config import settings
from app.rabbitmq.rabbitmq_queue import RabbitMQQueue


@lru_cache
def get_rabbitmq_queue() -> RabbitMQQueue:
    return RabbitMQQueue(
        amqp_url=settings.RABBITMQ_URL,
        queue_name=settings.RABBITMQ_QUEUE_NAME,
        durable=settings.RABBITMQ_QUEUE_DURABLE,
    )
