from elastic.elastic_connection import ElasticConn
from shared.logger.logger import Logger



logger = Logger.get_logger(__name__)

class Elastic_Update:

    @staticmethod
    def update_index(audio_transcriber, doc_id, index_name):
            es = ElasticConn.get_connection()
            logger.info("Connected for update index")
            response = es.update(
            index=index_name,
            id=doc_id,
            body={
                "doc": audio_transcriber
            }
        )
            logger.info("response: %s", response['result'])
            return