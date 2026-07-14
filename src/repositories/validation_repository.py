from src.database import SessionLocal
from src.models.validation import ValidationResult


class ValidationRepository:

    def save(self, dataset_id, result):

        session = SessionLocal()

        validation = ValidationResult(

            dataset_id=dataset_id,

            validation_status=result["status"],

            total_expectations=int(result["total"]),

            passed_expectations=int(result["passed"]),

            failed_expectations=int(result["failed"])

        )

        session.add(validation)

        session.commit()

        session.close()