from pathlib import Path
import os
from shared.logger.logger import Logger



logger = Logger.get_logger(__name__)


class MetadataBuilder:

    def extract_metadata(file: Path):
        metadata = {
        "file_path": str(file),
        "file_name": str(file.name),
        "extension" : str(file.suffix),
        "file_size" : str(os.path.getsize(file)),
        "date_created": int(os.path.getmtime(file) * 1000)
        }
        logger.info("Extract metadata file: %s", str(file.name))
        return metadata
    
