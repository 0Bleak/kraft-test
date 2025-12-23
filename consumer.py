from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    "food_orders",
    bootstrap_servers="kafka-kraft-test:9092",

    group_id="food_delivery_group",

    client_id="food-order-consumer",

    auto_offset_reset="earliest",
    enable_auto_commit=True,

    key_deserializer=lambda k: k.decode() if k else None,
    value_deserializer=lambda v: json.loads(v.decode()),
)

for _ in consumer:
    pass
