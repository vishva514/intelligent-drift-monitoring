from src.ai.prompt_builder import PromptBuilder
from src.ai.groq_client import GroqClient
from src.ai.ai_repository import AIRepository
from src.repositories.dataset_repository import DatasetRepository


class AIService:

    def __init__(self):

        self.prompt_builder = PromptBuilder()

        self.client = GroqClient()

        self.repository = AIRepository()

        self.dataset_repository = DatasetRepository()

    def generate(
        self,
        dataset_id,
        drift_result,
        semantic_result
    ):

        dataset = self.dataset_repository.get_by_id(dataset_id)

        prompt = self.prompt_builder.build(

            dataset.dataset_name,

            drift_result,

            semantic_result

        )

        response = self.client.invoke(

            prompt.format_messages()

        )

        explanation = response.content

        self.repository.save(

            dataset_id,

            "llama-3.3-70b-versatile",

            str(prompt),

            explanation

        )

        return explanation