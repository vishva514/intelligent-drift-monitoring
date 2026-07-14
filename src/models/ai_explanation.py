from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from src.models.base import Base


class AIExplanation(Base):

    __tablename__ = "ai_explanations"

    explanation_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    dataset_id = Column(
        Integer,
        ForeignKey("datasets.dataset_id")
    )

    model_name = Column(
        String(100)
    )

    prompt = Column(
        String(8000)
    )

    explanation = Column(
        String(8000)
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )