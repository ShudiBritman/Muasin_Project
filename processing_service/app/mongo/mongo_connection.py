import os
from pymongo import MongoClient
from shared.logger.logger import Logger



logger = Logger.get_logger(__name__)

class MongoConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.client = cls._connect_with_retry()
        return cls._instance

    @staticmethod
    def _connect_with_retry():
        uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
        try:
            client = MongoClient(uri)
            logger.info("Connected to mongo")
        except Exception as e:
            logger.error("Error: %s", e)
        return client

    def get_client(self):
        return self.client

    def get_db(self):
        db_name = "binary_voice"
        client = self.get_client()
        return client[db_name]

    def get_collection(self):
        db = self.get_db()
        return db["binary_voice"]