from ingestion.scanner import Scanner
from metadata_builder.metadata_builder import MetadataBuilder
from kafka.kafka_producer import ProduceMetaDataConn
from shared.logger.logger import Logger



logger = Logger.get_logger(__name__)




class Processor:

    @staticmethod
    def process_to_producer():
            files = Scanner.get_file_path()
            for file in files:
                metadata = MetadataBuilder.extract_metadata(file)
                try:
                    ProduceMetaDataConn.send_event_to_kafka(metadata)
                    logger.info("Sent to kafka %s", metadata)
                except Exception as e:
                     logger.error(e)
            return