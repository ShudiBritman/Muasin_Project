from gridfs import GridFS
from mongo.mongo_connection import MongoConnection
from shared.logger.logger import Logger



logger = Logger.get_logger(__name__)


class MongoDal:

    @staticmethod
    def get_db():
        return MongoConnection().get_db()
    

    @staticmethod
    def insert_file_to_mongo(file_voice, file_id, filename):
        db = MongoDal.get_db()
        fs = GridFS(db)
        
        with open(file_voice, "rb") as f:
            fs.put(f, _id=file_id, filename=filename, contentType="audio/mpeg")
        return