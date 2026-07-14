from pathlib import Path
from src.logger import logger


class FileManager:

    @staticmethod
    def check_file(path: str):

        file_path = Path(path)

        if not file_path.exists():
            logger.error(f"File not found: {path}")
            raise FileNotFoundError(path)

        if file_path.suffix != ".csv":
            logger.error("Only CSV files are supported.")
            raise ValueError("Invalid file type.")

        logger.info(f"File validation successful: {path}")

        return True