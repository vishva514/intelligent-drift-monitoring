from src.database import SessionLocal
from src.models.ai_explanation import AIExplanation


class AIRepository:

    def __init__(self):

        self.session = SessionLocal()

    def save(
        self,
        dataset_id,
        model_name,
        prompt,
        explanation
    ):

        record = AIExplanation(

            dataset_id=dataset_id,

            model_name=model_name,

            prompt=prompt,

            explanation=explanation

        )

        self.session.add(record)

        self.session.commit()