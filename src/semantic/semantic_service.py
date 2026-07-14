from src.semantic.semantic_detector import SemanticDetector
from src.semantic.semantic_repository import SemanticRepository


class SemanticService:

    def __init__(self):

        self.detector = SemanticDetector()

        self.repository = SemanticRepository()

    def detect(
        self,
        dataset_id,
        reference_df,
        current_df
    ):

        result = self.detector.detect(
            reference_df,
            current_df
        )

        relationships = []

        for item in result["relationships"]:

            relationships.append(item["relationship"])

        self.repository.save(

            dataset_id,

            "YES" if result["semantic_break"] else "NO",

            result["total_impacts"],

            ",".join(relationships)

        )

        return result