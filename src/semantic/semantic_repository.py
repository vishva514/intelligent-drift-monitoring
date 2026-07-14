from src.database import SessionLocal
from src.models.semantic import SemanticResult


class SemanticRepository:

    def __init__(self):

        self.session = SessionLocal()

    def save(
        self,
        dataset_id,
        semantic_break,
        total_impacts,
        impacted_relationships
    ):

        record = SemanticResult(

            dataset_id=dataset_id,

            semantic_break=semantic_break,

            total_impacts=total_impacts,

            impacted_relationships=impacted_relationships

        )

        self.session.add(record)

        self.session.commit()