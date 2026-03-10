from confluent_kafka import Producer
import json
import os
from shared.logger.logger import Logger



logger = Logger.get_logger(__name__)


kafka_host = os.getenv("KAFKA_HOST")
kafka_port = int(os.getenv("KAFKA_PORT"))
bootstrap_servers = f"{kafka_host}:{kafka_port}"

producer_config = {
    'bootstrap.servers': bootstrap_servers
}



class ProducerConn:

    producer = Producer(producer_config)
    logger.info("Producer id created")

    @staticmethod
    def send_id_to_kafka(event):
        value = json.dumps(event)
        try: 
            ProducerConn.producer.produce(
                topic="ID",
                value=value
            )
            logger.info("Send id to kafka")
            ProducerConn.producer.poll(0)
            ProducerConn.producer.flush()
        except Exception as e:
            logger.error("error: %s", e)
        return

