from elastic.elastic_connection import ElasticConn
from shared.logger.logger import Logger



logger = Logger.get_logger(__name__)


class ElasticUpdate:

    @staticmethod
    def update_bds(index, doc_id, data):

        es = ElasticConn.get_connection()

        response = es.update(
            index=index,
            id=doc_id,
            body={
                "doc": data
            }
        )
        logger.info("response: %s", response['result'])