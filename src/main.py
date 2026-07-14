from src.database import create_database
from src.ingestion import DataIngestion

from src.repositories.dataset_repository import DatasetRepository
from src.repositories.validation_repository import ValidationRepository
from src.semantic.semantic_service import SemanticService
from src.ai.ai_service import AIService
from src.reporting.csv_exporter import CSVExporter

from src.services.validation_service import ValidationService
from src.data_loader import load_data
from src.drift.drift_service import DriftService
def main():

    create_database()

    ingestion = DataIngestion()

    df, dataset_id = ingestion.ingest("data/raw/reference/titanic_reference.csv")

    validator = ValidationService()

    result = validator.validate(df)

    validation_repo = ValidationRepository()

    validation_repo.save(
        dataset_id,
        result
)

    print(result)
    reference_df = load_data(
        "data/raw/reference/titanic_reference.csv"
    )

    current_df = load_data(
        "data/raw/current/titanic_current.csv"
    )

    drift_service = DriftService()

    drift_result = drift_service.detect(
        dataset_id,
        reference_df,
        current_df
    )

    print("\n===== Drift Detection =====")

    print(drift_result)
    
    semantic_service = SemanticService()
    semantic_result = semantic_service.detect(dataset_id,

    reference_df,

    current_df)
    print("\n===== Semantic Monitoring =====")

    print(semantic_result)

    ai_service = AIService()

    ai_explanation = ai_service.generate(dataset_id,

    drift_result,

    semantic_result)

    print("\n===== AI EXPLANATION =====\n")
    print(ai_explanation)

    exporter = CSVExporter()

    exporter.export_all()


if __name__ == "__main__":

    main()