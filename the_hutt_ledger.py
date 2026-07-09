import json
import pika
from config import RABBITMQ_HOST, RABBITMQ_PASSWORD, RABBITMQ_PORT, RABBITMQ_USER

parameters = pika.ConnectionParameters(
    host=RABBITMQ_HOST,
    port=RABBITMQ_PORT,
    credentials=pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASSWORD),
)

channel = pika.BlockingConnection(parameters).channel()


def on_message(ch, method, properties, body):
    data = json.loads(body.decode("utf-8"))
    match data["event"]:
        case "PART_PURCHASED":
            print(
                f'[JABBA] "Ah, {data["pilot_name"]} s\'équipe... Taxez-le un peu plus la prochaine fois."'
            )
        case _:
            pass
    ch.basic_ack(delivery_tag=method.delivery_tag)


channel.basic_consume(queue="market.purchase", on_message_callback=on_message)

channel.start_consuming()
