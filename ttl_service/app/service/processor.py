from ttl.ttl_engine import Transcirber
from elastic.elastic_update import Elastic_Update
from shared.logger.logger import Logger
from kafka_producer.producer import ProducerConn




logger = Logger.get_logger(__name__)



class Processor:

    @staticmethod
    def process_ttl(metadata):
        doc_id = metadata['id']
        logger.info("File id: %s", doc_id)
        file_path = metadata['file_path']
        text_audio = Transcirber.process_transcriber_ttl(file_path)
        logger.info("Text audio: %s", text_audio)
        Elastic_Update.update_index(text_audio, doc_id, index_name="voice_files")
        ProducerConn.send_id_to_kafka({"id":doc_id})