from sqlalchemy import Column, Integer, String, Float, ForeignKey
from src.models.base import Base
from sqlalchemy import DateTime
from sqlalchemy.sql import func

class SemanticResult(Base):

    __tablename__ = "semantic_results"

    semantic_id = Column(Integer, primary_key=True, autoincrement=True)

    dataset_id = Column(
        Integer,
        ForeignKey("datasets.dataset_id")
    )

    semantic_break = Column(String(10))

    total_impacts = Column(Integer)

    impacted_relationships = Column(String(2000))

    created_at = Column(
    DateTime,
    server_default=func.now()
)