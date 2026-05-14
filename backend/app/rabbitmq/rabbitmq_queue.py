from collections.abc import Callable
from typing import Any


class RabbitMQQueue:
    def __init__(self, amqp_url: str, queue_name: str, durable: bool = True) -> None:
        self._amqp_url = amqp_url
        self._queue_name = queue_name
        self._durable = durable

    def publish_message(self, message: str) -> None:
        pika = self._load_pika()
        connection, channel = self._open_channel(pika)
        try:
            channel.basic_publish(
                exchange="",
                routing_key=self._queue_name,
                body=message.encode("utf-8"),
                properties=pika.BasicProperties(delivery_mode=2 if self._durable else 1),
            )
        finally:
            connection.close()

    def consume_messages(self, callback: Callable[[Any, Any, Any, bytes], None]) -> None:
        pika = self._load_pika()
        connection, channel = self._open_channel(pika)

        def _on_message(channel: Any, method: Any, properties: Any, body: bytes) -> None:
            callback(channel, method, properties, body)

        channel.basic_qos(prefetch_count=1)
        channel.basic_consume(
            queue=self._queue_name,
            on_message_callback=_on_message,
            auto_ack=False,
        )
        try:
            channel.start_consuming()
        finally:
            connection.close()

    def _open_channel(self, pika: Any) -> tuple[Any, Any]:
        connection_parameters = pika.URLParameters(self._amqp_url)
        connection = pika.BlockingConnection(connection_parameters)
        channel = connection.channel()
        channel.queue_declare(queue=self._queue_name, durable=self._durable)
        return connection, channel

    @staticmethod
    def _load_pika() -> Any:
        try:
            import pika
        except ImportError as exc:
            raise RuntimeError("pika is required to use RabbitMQQueue.") from exc

        return pika
