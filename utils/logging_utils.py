import logging
from typing import Optional
from pathlib import Path

class LoggingUtils:
    @staticmethod
    def setup_logging(
        log_file: Optional[str] = None,
        console_level: int = logging.INFO,
        file_level: int = logging.DEBUG,
        format_str: str = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    ) -> None:
        """Configure logging with both console and file handlers"""
        logger = logging.getLogger()
        logger.setLevel(logging.DEBUG)

        # Clear existing handlers
        for handler in logger.handlers[:]:
            logger.removeHandler(handler)

        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(console_level)
        console_handler.setFormatter(logging.Formatter(format_str))
        logger.addHandler(console_handler)

        # File handler if log file specified
        if log_file:
            log_path = Path(log_file)
            log_path.parent.mkdir(parents=True, exist_ok=True)
            file_handler = logging.FileHandler(log_file)
            file_handler.setLevel(file_level)
            file_handler.setFormatter(logging.Formatter(format_str))
            logger.addHandler(file_handler)

    @staticmethod
    def get_logger(name: str) -> logging.Logger:
        """Get a configured logger instance"""
        return logging.getLogger(name)