from confluent_kafka import Consumer
import json
import os
from shared.logger.logger import Logger
from service.processor import Processor



logger = Logger.get_logger(__name__)




kafka_host = os.getenv("KAFKA_HOST")
kafka_port = int(os.getenv("KAFKA_PORT"))
bootstrap_servers = f"{kafka_host}:{kafka_port}"


class ConsumerTTLConn:

    @staticmethod
    def create_consumer():
        config = {
            'bootstrap.servers':bootstrap_servers,
            'group.id': 'transcribe',
            'auto.offset.reset': 'earliest'
        }
        return Consumer(config)
    
    @staticmethod
    def handle_message(msg):
        value = msg.value().decode('utf-8')
        try: 
            file_path = json.loads(value)
            Processor.process_ttl(file_path)

        except Exception as e:
            logger.info(e)



    @staticmethod
    def consumer_transcriber_loop():
        consumer = ConsumerTTLConn.create_consumer()
        logger.info("Consumer ttl created")

        consumer.subscribe(['TRANSCRIBER'])
        logger.info("connected to 'TRANSCRIBER' topic")
        try:
            while True:
                msg = consumer.poll(1.0)

                if msg is None:
                    continue

                if msg.error():
                    logger.error("msg error: %s", msg.error())
                    continue
                ConsumerTTLConn.handle_message(msg)
        finally:
            consumer.close()