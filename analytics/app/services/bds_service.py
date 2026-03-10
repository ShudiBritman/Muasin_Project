from shared.logger.logger import Logger
from utils.utils import count_all_words



logger = Logger.get_logger(__name__)



hostile_words = ["Genocide", "Apartheid", "Massacre", "Nakba", "Displacement", "Blockade", "Occupation", "Refugees", "ICC", "BDS"]
less_hostile_words = ["Freedom", "Flotilla", "Resistance", "Liberation", "Gaza", "Ceasefire", "Protest", "UNRWA"]
pairs_hostil = ["Humanitarian Crisis", "War Crimes"]
pairs_less_hostil = ["Free Palestine"]

lower_hostile_words = [item.lower() for item in hostile_words]
lower_less_hostile_words = [item.lower() for item in less_hostile_words]
lower_ph = [item.lower() for item in pairs_hostil]
lower_less_ph = [item.lower() for item in pairs_less_hostil]


class Analyze:

    @staticmethod
    def analyze(transcription):
        h_count, less_h_count, p_count, less_p_count = Analyze.sum_count(transcription)
        
        sum_hostile = h_count + (less_h_count / 2) + p_count + less_p_count

        score = Analyze.calculate_score(sum_hostile, len(transcription.split()))
        threat = Analyze.calculate_hostile(score)
        is_bds = score >= 6

        return {
            "bds_score": score,
            "bds_threat_level": threat,
            "is_bds": is_bds
        }

    @staticmethod
    def calculate_hostile(score):

        if score >= 6:
            return "high"

        elif score >= 2:
            return "meduim"

        else:
            return "none"
        

    @staticmethod
    def sum_count(transcription):
        hostile_count = count_all_words(transcription, lower_hostile_words)
        less_hostil_count = count_all_words(transcription, lower_less_hostile_words)
        pairs_hostil = count_all_words(transcription, lower_ph)
        less_pairs_hostile = count_all_words(transcription, lower_less_ph)
        return hostile_count, less_hostil_count, pairs_hostil, less_pairs_hostile
    

    @staticmethod
    def calculate_score(words_count, length_transcription):
        hostile_percent = (words_count / length_transcription) * 100
        return hostile_percent