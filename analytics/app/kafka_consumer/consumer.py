from confluent_kafka import Consumer
from services.processor import Processor
import json
import os
from shared.logger.logger import Logger



logger = Logger.get_logger(__name__)




kafka_host = os.getenv("KAFKA_HOST")
kafka_port = int(os.getenv("KAFKA_PORT"))
bootstrap_servers = f"{kafka_host}:{kafka_port}"


class ConsumerConn:

    @staticmethod
    def create_consumer():
        config = {
            'bootstrap.servers':bootstrap_servers,
            'group.id': 'bds_analyzer',
            'auto.offset.reset': 'earliest'
        }
        return Consumer(config)
    
    @staticmethod
    def handle_message(msg):
        value = msg.value().decode('utf-8')
        try: 
            data = json.loads(value)
            doc_id = data['id']
            logger.info("id: %s", doc_id)
            Processor.process(doc_id)
        except Exception as e:
            logger.error("PROCESS FAILED: %s", e)



    @staticmethod
    def consumer_loop():
        consumer = ConsumerConn.create_consumer()
        logger.info("Consumer metadata created")

        consumer.subscribe(['ID'])
        logger.info("connected to 'ID' topic")
        try:
            while True:
                msg = consumer.poll(1.0)
                if msg is None:
                    continue
                if msg.error():
                    logger.error("msg error: %s", msg.error())
                    continue
                ConsumerConn.handle_message(msg)
        finally:
            consumer.close()


            