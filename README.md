# Kraft Kafka test (shipped with apache kafka 4.1.1 the first version to completely get rid of zoopeker) yes ! no more zookeper

### to run this project run 
#### docker compose build
#### docker compose up -d

### to verify everything run 
#### docker ps -a
#### docker image ls
#### docker network ls

PS: kafka 4.1.1 removed the automatic topic creation (auto.create.topics.enable : true ) so this feature is removed and we will need to create out topic 
#### run shell inside the kafka container
docker exec -it kafka-kraft-test /bin/sh -c "/opt/kafka/bin/kafka-topics.sh --create --topic food_orders --partitions 1 --replication-factor 1 --boots
trap-server localhost:9092"

and check logs 
docker logs stream-store_food_order_producer_1
docker logs stream-store_food_order_consumer_1
docker logs kafka-kraft-test

=> open this in browser to see kafka UI 
#### http://localhost:8080
