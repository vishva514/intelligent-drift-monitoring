from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.models.base import Base
from src.models.dataset import Dataset
from src.models.validation import ValidationResult
from src.models.drift import DriftResult
from src.models.semantic import SemanticResult
from src.models.ai_explanation import AIExplanation

DATABASE_URL = "sqlite:///database/drift_monitor.db"

engine = create_engine(DATABASE_URL, echo=False)

SessionLocal = sessionmaker(bind=engine)


def create_database():

    Base.metadata.create_all(bind=engine)