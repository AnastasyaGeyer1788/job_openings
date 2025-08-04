# Конфигурация логирования
import logging
import os
from pathlib import Path
from datetime import datetime
from ..config.settings import LOG_DIR

def setup_logging():
    """
    Настройка системы логирования
    """
    log_dir = Path(LOG_DIR)
    log_dir.mkdir(exist_ok=True)

    log_file = log_dir / f"vacancies_{datetime.now().strftime('%Y%m%d')}.log"

    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )