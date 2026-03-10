from services.bds_service import Analyze
from elastic.elastic_update import ElasticUpdate
from elastic.bds_queries import BDSQueries
from shared.logger.logger import Logger



logger = Logger.get_logger(__name__)


class Processor:

    @staticmethod
    def process(doc_id):
        transcription = BDSQueries.get_doc_by_id(doc_id)
        result = Analyze.analyze(transcription)
        logger.info("Analyze result: %s", result)

        ElasticUpdate.update_bds(
            index="voice_files",
            doc_id=doc_id,
            data=result
        )
