import time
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

from src.monitoring.prometheus_metrics import (
    start_metrics_server,
    record_validation_result,
    record_drift_result,
    record_semantic_result,
    record_ai_explanation
)


def main():

    # ============================================================
    # 1. START PROMETHEUS METRICS SERVER
    # ============================================================

    start_metrics_server(8000)


    # ============================================================
    # 2. CREATE DATABASE
    # ============================================================

    create_database()


    # ============================================================
    # 3. DATA INGESTION
    # ============================================================

    ingestion = DataIngestion()

    df, dataset_id = ingestion.ingest(
        "data/raw/reference/titanic_reference.csv"
    )


    # ============================================================
    # 4. DATA VALIDATION
    # ============================================================

    validator = ValidationService()

    validation_result = validator.validate(df)

    validation_repo = ValidationRepository()

    validation_repo.save(
        dataset_id,
        validation_result
    )

    print("\n===== Data Validation =====")
    print(validation_result)


    # Record validation metrics for Prometheus
    record_validation_result(
        validation_result["status"]
    )


    # ============================================================
    # 5. LOAD REFERENCE AND CURRENT DATA
    # ============================================================

    reference_df = load_data(
        "data/raw/reference/titanic_reference.csv"
    )

    current_df = load_data(
        "data/raw/current/titanic_current.csv"
    )


    # ============================================================
    # 6. DRIFT DETECTION
    # ============================================================

    drift_service = DriftService()

    drift_result = drift_service.detect(
        dataset_id,
        reference_df,
        current_df
    )

    print("\n===== Drift Detection =====")
    print(drift_result)


    # Record drift metrics for Prometheus
    record_drift_result(
        drift_result["drift_detected"],
        drift_result["drift_score"]
    )


    # ============================================================
    # 7. SEMANTIC MONITORING
    # ============================================================

    semantic_service = SemanticService()

    semantic_result = semantic_service.detect(
        dataset_id,
        reference_df,
        current_df
    )

    print("\n===== Semantic Monitoring =====")
    print(semantic_result)


    # Record semantic monitoring metrics
    record_semantic_result(
        semantic_result["semantic_break"]
    )


    # ============================================================
    # 8. AI EXPLANATION
    # ============================================================

    ai_service = AIService()

    ai_explanation = ai_service.generate(
        dataset_id,
        drift_result,
        semantic_result
    )

    print("\n===== AI EXPLANATION =====\n")
    print(ai_explanation)


    # Record AI explanation metric
    record_ai_explanation()


    # ============================================================
    # 9. EXPORT RESULTS TO CSV
    # ============================================================

    exporter = CSVExporter()

    exporter.export_all()


    # ============================================================
    # 10. COMPLETION MESSAGE
    # ============================================================

    print("\n========================================")
    print("Monitoring pipeline completed successfully.")
    print("Prometheus metrics available at:")
    print("http://localhost:8000/metrics")
    print("========================================")
    print("Metrics server is running.")
    print("Keep this terminal open.")
    print("Press Ctrl+C to stop the application.")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nMonitoring application stopped.")


if __name__ == "__main__":
    main()