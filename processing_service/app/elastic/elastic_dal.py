from elastic.elastic_connection import ElasticConn
from shared.logger.logger import Logger



logger = Logger.get_logger(__name__)



class ElasticDal:

    @staticmethod
    def get_connection():
        return ElasticConn.get_connection()


    @staticmethod
    def create_index(index_name):
        es = ElasticDal.get_connection()
        mapping = {
                'mappings':{
                    'properties':{
                            'file_name':{'type': "text"},
                            "file_path":{"type": "text"},
                            "extension":{"type": "keyword"},
                            "file_size":{"type": "long"},
                            "date_created":{"type": "date"},
                            "transcription": {"type": "text"}
                    }
                }
            }
        
        if es.indices.exists(index=index_name):
            logger.info("Index exist")
            return
        
        es.indices.create(index=index_name, body=mapping)
        logger.info("Index created")
        return
        
        

    @staticmethod
    def insert_to_index(metadata, index_name):
        ElasticDal.create_index(index_name)
        file_id = metadata['id']
        logger.info("File id: %s", file_id)
        es = ElasticDal.get_connection()
        response = es.index(index=index_name, id=file_id, document=metadata)
        logger.info("response: %s", response['result'])
        return
