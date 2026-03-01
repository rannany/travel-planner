"""Loguru configuration — replaces stdlib logging for the entire app."""

import logging
import sys

from loguru import logger


class InterceptHandler(logging.Handler):
    """Redirect stdlib logging (uvicorn, sqlalchemy, etc.) to loguru."""

    def emit(self, record: logging.LogRecord) -> None:
        try:
            level = logger.level(record.levelname).name
        except ValueError:
            level = record.levelno

        frame, depth = logging.currentframe(), 2
        while frame and frame.f_code.co_filename == logging.__file__:
            frame = frame.f_back
            depth += 1

        logger.opt(depth=depth, exception=record.exc_info).log(level, record.getMessage())


def setup_logging(log_level: str = "INFO", json_logs: bool = False) -> None:
    """Configure loguru as the single logging sink."""
    logger.remove()

    fmt = (
        "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
        "<level>{message}</level>"
    )

    logger.add(
        sys.stderr,
        format=fmt if not json_logs else None,
        serialize=json_logs,
        level=log_level,
        colorize=not json_logs,
    )

    logger.add(
        "logs/app.log",
        rotation="10 MB",
        retention="7 days",
        compression="gz",
        level=log_level,
        format=fmt,
    )

    logger.add(
        "logs/errors.log",
        rotation="10 MB",
        retention="30 days",
        compression="gz",
        level="ERROR",
        format=fmt,
        backtrace=True,
        diagnose=True,
    )

    # Intercept stdlib loggers
    for name in ["uvicorn", "uvicorn.access", "uvicorn.error", "sqlalchemy.engine", "fastapi"]:
        stdlib_logger = logging.getLogger(name)
        stdlib_logger.handlers = [InterceptHandler()]
        stdlib_logger.propagate = False

    logging.root.handlers = [InterceptHandler()]
    logging.root.setLevel(log_level)
