from elastic.elastic_connection import ElasticConn
from shared.logger.logger import Logger



logger = Logger.get_logger(__name__)





class BDSQueries:

    @staticmethod
    def count_all_words(index, doc_id, hostile_words, less_hostile_words):
        es =ElasticConn.get_connection()
        
        query = {
            "query": {
                "ids": {
                    "values": [str(doc_id)]
                }
            },
            "script_fields": {

                "hostile_count": {
                    "script": {
                        "lang": "painless",
                        "params": {
                            "words": hostile_words
                        },
                        "source": """
                        if (params._source.transcription == null) {
                            return 0;
                        }

                        String text = params._source.transcription.toLowerCase();
                        int count = 0;

                        for (String word : params.words) {

                            int index = text.indexOf(word);

                            while (index != -1) {
                                count += 1;
                                index = text.indexOf(word, index + word.length());
                            }

                        }

                        return count;
                        """
                    }
                },

                "less_hostile_count": {
                    "script": {
                        "lang": "painless",
                        "params": {
                            "words": less_hostile_words
                        },
                        "source": """
                        String text = params._source.transcription.toLowerCase();
                        int count = 0;

                        for (String word : params.words) {

                            int index = text.indexOf(word);

                            while (index != -1) {
                                count += 1;
                                index = text.indexOf(word, index + word.length());
                            }

                        }

                        return count;
                        """
                    }
                }

            }
        }

        res = es.search(index=index, body=query)

        hits = res["hits"]["hits"]

        if not hits:
            logger.warning("Document not found: %s", doc_id)
            return 0, 0

        fields = hits[0]["fields"]

        hostile_count = fields["hostile_count"][0]
        less_hostile_count = fields["less_hostile_count"][0]
        logger.info("Hostile: %s", hostile_count)
        return hostile_count, less_hostile_count