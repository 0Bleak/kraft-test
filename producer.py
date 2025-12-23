from kafka import KafkaProducer
import json
import uuid

producer = KafkaProducer(
    bootstrap_servers="kafka-kraft-test:9092",

    client_id="food-order-producer",

    key_serializer=lambda k: k.encode(),
    value_serializer=lambda v: json.dumps(v).encode(),

    acks="all",
)

orders = [
    {"order_id": 1, "item": "Pizza", "quantity": 2},
    {"order_id": 2, "item": "Burger", "quantity": 1},
    {"order_id": 3, "item": "Sushi", "quantity": 4},
]

for order in orders:
    producer.send(
        topic="food_orders",

        key=f"order-{order['order_id']}",

        headers=[
            ("event", b"food_order_created"),
            ("service", b"order-service"),
            ("trace_id", str(uuid.uuid4()).encode()),
        ],

        value=order,
    )

producer.flush()
producer.close()
