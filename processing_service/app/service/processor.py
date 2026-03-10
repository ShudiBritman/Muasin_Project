from pathlib import Path
from elastic.elastic_dal import ElasticDal
from mongo.mongo_dal import MongoDal
from shared.logger.logger import Logger



logger = Logger.get_logger(__name__)



class Processor:

    @staticmethod
    def process_metadata_consumer(metadata):
        file_path = Path(metadata['file_path'])
        ElasticDal.insert_to_index(metadata=metadata, index_name="voice_files")
        MongoDal.insert_file_to_mongo(file_voice=file_path, file_id=metadata['id'], filename=metadata['file_name'])
        return