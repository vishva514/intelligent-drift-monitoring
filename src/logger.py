import logging
from config.settings import CONFIG

def setup_logger():
    """
    Configure and return the application logger.
    """

    logging.basicConfig(
        filename=CONFIG["logging"]["file"],
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

    return logging.getLogger("DriftMonitor")
logger = setup_logger()