# app/utils/logger.py
import logging
from pathlib import Path
import os

# Ensure logs directory exists
BASE_DIR = Path(__file__).resolve().parent.parent.parent
LOG_DIR = BASE_DIR / "logs"

os.makedirs(LOG_DIR, exist_ok=True)

def get_logger(name: str, filename: str = "default_logs.log", level=logging.INFO):
    """
    Creates and returns a custom logger that writes to a specific log file.

    Args:
        name (str): Unique name of the logger (e.g. "database_logger").
        filename (str): Log filename (e.g. "database.log").
        level (int): Logging level.
        prefix (str): Optional tag (e.g. "[DATABASE]").
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        file_path = os.path.join(LOG_DIR, filename)
        handler = logging.FileHandler(file_path, encoding="utf-8")
        formatter = logging.Formatter('%(asctime)s --|-- %(name)s --|-- %(levelname)s --|--  %(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
