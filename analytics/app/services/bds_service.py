from elastic.bds_queries import BDSQueries
from shared.logger.logger import Logger



logger = Logger.get_logger(__name__)



hostile_words = ["Genocide", "War Crimes", "Apartheid", "Massacre", "Nakba", "Displacement", "Humanitarian Crisis", "Blockade", "Occupation", "Refugees", "ICC", "BDS"]
less_hostile_words = ["Freedom", "Flotilla", "Resistance", "Liberation", "Free Palestine", "Gaza", "Ceasefire", "Protest", "UNRWA"]

lower_hostile_words = [item.lower() for item in hostile_words]
lower_less_hostile_words = [item.lower() for item in less_hostile_words]


class Analyze:

    @staticmethod
    def analyze(doc_id):
        hostile_count, less_hostile_count = BDSQueries.count_all_words(
            index="voice_files",
            doc_id=doc_id,
            hostile_words=lower_hostile_words,
            less_hostile_words=lower_less_hostile_words
        )
        
        score = hostile_count + (less_hostile_count / 2)

        threat = Analyze.calculate_hostile(score)
        is_bds = score >= 5

        return {
            "bds_score": score,
            "bds_threat_level": threat,
            "is_bds": is_bds
        }

    @staticmethod
    def calculate_hostile(score):

        if score >= 5:
            return "hostile"

        elif score >= 2:
            return "suspicious"

        else:
            return "neutral"