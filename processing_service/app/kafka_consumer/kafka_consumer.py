from confluent_kafka import Consumer
from service.processor import Processor
from kafka_producer.producer import ProducerConn
from utils.utils import build_response_to_transaction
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
            'group.id': 'metadata',
            'auto.offset.reset': 'earliest'
        }
        return Consumer(config)
    
    @staticmethod
    def handle_message(msg):
        value = msg.value().decode('utf-8')
        try: 
            metadata = json.loads(value)
            logger.info("Metadata: %s", metadata)
            metadata['id'] = hash(metadata['file_path'])
            file_path = str(metadata['file_path'])
            to_audio_consumer = build_response_to_transaction(file_path ,metadata['id'])
            Processor.process_metadata_consumer(metadata)
            ProducerConn.send_trabscriber_to_kafka(to_audio_consumer)

        except Exception as e:
            print(e)



    @staticmethod
    def consumer_loop():
        consumer = ConsumerConn.create_consumer()
        logger.info("Consumer metadata created")

        consumer.subscribe(['METADATA'])
        logger.info("connected to 'METADATA' topic")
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


            