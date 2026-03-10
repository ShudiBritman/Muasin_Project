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


class ProduceMetaDataConn:

    producer = Producer(producer_config)
    logger.info("Producer metadata created")

    @staticmethod
    def send_event_to_kafka(event):
        value = json.dumps(event)
        try: 
            ProduceMetaDataConn.producer.produce(
                topic="METADATA",
                value=value
            )
            ProduceMetaDataConn.producer.poll(0)
            ProduceMetaDataConn.producer.flush()
            
        except Exception as e:
            logger.error("error: %s", e)
        return