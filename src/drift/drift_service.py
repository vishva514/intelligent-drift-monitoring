from src.drift.drift_detector import DriftDetector
from src.drift.drift_repository import DriftRepository


class DriftService:

    def __init__(self):

        self.detector = DriftDetector()
        self.repository = DriftRepository()

    def detect(self, dataset_id, reference_df, current_df):

        result = self.detector.detect(
            reference_df,
            current_df
        )

        drift_detected = result["dataset_drift"]
        drift_score = result["drift_score"]
        severity = result["severity"]
        drifted_columns = result["drifted_columns"]

        self.repository.save(
    dataset_id,

    "YES" if result["dataset_drift"] else "NO",

    result["drift_score"],

    result["severity"],

    ",".join(result["drifted_columns"])

        )

        return {

            "drift_detected": drift_detected,

            "drift_score": drift_score,

            "severity": severity,

            "drifted_columns": drifted_columns

        }