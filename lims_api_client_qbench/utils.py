"""
Utility functions: logging setup.
"""

import logging
import os

LOG_DIR = "logs"
LOG_FILE = "lims_api_client.log"

# Create logs directory if missing
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)

    if not logger.handlers:
        logger.setLevel(logging.INFO)

        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        # --- Console handler ---
        console = logging.StreamHandler()
        console.setFormatter(formatter)
        logger.addHandler(console)

        # --- File handler ---
        file_path = os.path.join(LOG_DIR, LOG_FILE)
        file_handler = logging.FileHandler(file_path)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
