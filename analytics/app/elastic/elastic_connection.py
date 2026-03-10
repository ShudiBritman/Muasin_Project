import os
from elasticsearch import Elasticsearch
from shared.logger.logger import Logger



logger = Logger.get_logger(__name__)


elatic_host = os.getenv("ELASTIC_HOST")
elastic_port = os.getenv("ELASTIC_PORT")

class ElasticConn:

    @staticmethod
    def get_connection():
        for _ in range(30):
            try:
                uri = f"http://{elatic_host}:{elastic_port}"
                es = Elasticsearch(uri)
                if es.ping():
                    logger.info("connected to elasticsearch")
                    return es
            except Exception as e:
                logger.error(e)
        
        