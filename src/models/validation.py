from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from sqlalchemy.sql import func
from src.models.base import Base


class ValidationResult(Base):

    __tablename__ = "validation_results"

    validation_id = Column(Integer, primary_key=True, autoincrement=True)

    dataset_id = Column(Integer, ForeignKey("datasets.dataset_id"))

    validation_status = Column(String(20))

    total_expectations = Column(Integer)

    passed_expectations = Column(Integer)

    failed_expectations = Column(Integer)

    validation_time = Column(DateTime, default=datetime.utcnow)

    created_at = Column(DateTime, server_default= func.now())
