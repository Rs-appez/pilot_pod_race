import json

import pika
from pika.adapters.blocking_connection import BlockingChannel

from config import RABBITMQ_HOST, RABBITMQ_PASSWORD, RABBITMQ_PORT, RABBITMQ_USER


class BrokerManager:
    parametters = pika.ConnectionParameters(
        host=RABBITMQ_HOST,
        port=RABBITMQ_PORT,
        credentials=pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASSWORD),
    )
    connection = pika.BlockingConnection(parametters)
    channel: BlockingChannel | None = None

    @classmethod
    def _init_channel(cls):
        if cls.channel is None or cls.channel.is_closed:
            cls.channel = cls.connection.channel()

    @classmethod
    def publish_message(cls, queue_name: str, data: dict):
        if cls.channel is None or cls.channel.is_closed:
            cls._init_channel()

        if cls.channel:
            cls.channel.queue_declare(queue=queue_name, durable=True)
            cls.channel.basic_publish(
                exchange="",
                routing_key=queue_name,
                body=json.dumps(data).encode("utf-8"),
            )
        else:
            raise Exception("Channel is not initialized or closed.")
