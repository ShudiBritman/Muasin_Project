from services.bds_service import Analyze
from elastic.elastic_update import ElasticUpdate
from shared.logger.logger import Logger



logger = Logger.get_logger(__name__)


class Processor:

    @staticmethod
    def process(doc_id):
        logger.info("PROCESSOR STARTED")

        try:
            result = Analyze.analyze(doc_id)
            logger.info("Analyze result: %s", result)

            ElasticUpdate.update_bds(
                index="voice_files",
                doc_id=doc_id,
                data=result
            )

        except Exception as e:
            logger.error("Processor failed for %s : %s", doc_id, e)