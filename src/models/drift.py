from sqlalchemy import Column, Integer, Float, String, DateTime
from datetime import datetime

from sqlalchemy import DateTime
from sqlalchemy.sql import func
from src.models.base import Base


class DriftResult(Base):

    __tablename__ = "drift_results"

    drift_id = Column(Integer, primary_key=True)

    dataset_id = Column(Integer)

    drift_detected = Column(String)

    drift_score = Column(Float)
    severity = Column(String(20)) 

    drifted_columns = Column(String)

    created_at = Column(DateTime, server_default=func.now())