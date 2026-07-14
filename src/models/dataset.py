from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from src.models.base import Base


class Dataset(Base):

    __tablename__ = "datasets"

    dataset_id = Column(Integer, primary_key=True, autoincrement=True)

    dataset_name = Column(String(255), nullable=False)

    total_rows = Column(Integer)

    total_columns = Column(Integer)

    ingestion_time = Column(DateTime, default=datetime.utcnow)