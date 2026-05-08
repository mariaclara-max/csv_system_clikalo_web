import logging
import sys
from pathlib import Path

def setup_logger(log_filename="system_process.log"):
    """Configura un logger que escribe en consola y en un archivo de texto."""
    
    logger = logging.getLogger("BounceSystem")
    logger.setLevel(logging.INFO)

    # Evitar duplicar handlers si se llama varias veces
    if not logger.handlers:
        formatter = logging.Formatter(
            '%(asctime)s | %(levelname)s | %(message)s', 
            datefmt='%Y-%m-%d %H:%M:%S'
        )

        # Handler para archivo
        file_handler = logging.FileHandler(log_filename, encoding='utf-8')
        file_handler.setFormatter(formatter)

        # Handler para consola
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger