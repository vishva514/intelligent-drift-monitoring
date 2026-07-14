from src.file_manager import FileManager
from src.data_loader import load_data
from src.metadata import DatasetMetadata
from src.logger import logger

from src.repositories.dataset_repository import DatasetRepository


class DataIngestion:

    def ingest(self, file_path):

        logger.info("Starting Data Ingestion")

        FileManager.check_file(file_path)

        df = load_data(file_path)

        metadata = DatasetMetadata.generate(df, file_path)

        repository = DatasetRepository()

        # Save dataset metadata and get dataset_id
        dataset_id = repository.save(metadata)

        logger.info("Data Ingestion Completed")

        # Return DataFrame and dataset_id
        return df, dataset_id