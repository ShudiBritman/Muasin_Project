from pathlib import Path
from shared.logger.logger import Logger



logger = Logger.get_logger(__name__)



p = Path("/data/audio")


class Scanner:

    @staticmethod
    def get_file_path():
        files = []
        for file in p.iterdir():
            if file.is_file():
                if file.suffix == ".wav":
                    files.append(Path(file))
                else:
                    logger.error("Incorrect suffix: %s", file.suffix)
            else:
                logger.error("Not file: %s", file)
        return files
        