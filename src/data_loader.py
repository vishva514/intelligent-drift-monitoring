import pandas as pd
from src.logger import logger


def load_data(path):
    """
    Load CSV dataset.
    """

    try:
        df = pd.read_csv(path)

        logger.info(f"Loaded dataset successfully: {path}")

        return df

    except Exception as e:
        logger.error(f"Error loading dataset: {e}")

        raise