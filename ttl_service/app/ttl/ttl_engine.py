import speech_recognition as sr
from shared.logger.logger import Logger
import json



logger = Logger.get_logger(__name__)





class Transcirber:

    @staticmethod
    def process_transcriber_ttl(file_path):
        r = sr.Recognizer()
        text_audio = Transcirber.audio_transcriber(file_path, r)
        return {"transcription": text_audio}


    @staticmethod
    def audio_transcriber(file_path, r: sr.Recognizer):
        try:
            with sr.AudioFile(file_path) as source:
                audio = r.record(source)

            command = r.recognize_google(audio)
            return command

        except sr.UnknownValueError:
            logger.error("Speech recognition could not understand audio")
            return ""

        except sr.RequestError as e:
            logger.error("Google API error: %s", e)
            return ""