from src.database import SessionLocal
from src.models.drift import DriftResult


class DriftRepository:

    def __init__(self):
        self.session = SessionLocal()

    def save(
        self,
        dataset_id,
        drift_detected,
        drift_score,
        severity,
        drifted_columns,
    ):

        record = DriftResult(
            dataset_id=dataset_id,
            drift_detected=drift_detected,
            drift_score=drift_score,
            severity=severity,
            drifted_columns=drifted_columns,
        )

        self.session.add(record)
        self.session.commit()