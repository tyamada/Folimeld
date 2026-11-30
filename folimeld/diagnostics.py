"""Bounded local diagnostics; never include PDF contents or passwords."""
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

_LOG_PATH: Path | None = None


def current_log_path() -> Path | None:
    """Return the active local diagnostics log file path, if configured."""
    return _LOG_PATH


def read_recent_logs(max_bytes: int = 64 * 1024) -> str:
    """Read the tail of the local diagnostics log file (never auto-transmitted)."""
    if _LOG_PATH is None or not _LOG_PATH.exists():
        return ""
    try:
        data = _LOG_PATH.read_bytes()
    except OSError:
        return ""
    if len(data) > max_bytes:
        data = data[-max_bytes:]
    return data.decode("utf-8", errors="replace")


def configure_logging(directory: str | Path, *, strict: bool = False) -> None:
    global _LOG_PATH
    logger = logging.getLogger('folimeld')
    if logger.handlers:
        return
    try:
        root = Path(directory)
        root.mkdir(parents=True, exist_ok=True)
        log_file = root / 'folimeld.log'
        handler = RotatingFileHandler(log_file, maxBytes=1024 * 1024,
                                      backupCount=2, encoding='utf-8')
        _LOG_PATH = log_file
    except OSError:
        if strict:
            raise
        # Diagnostics must not prevent startup on a read-only profile.
        logger.addHandler(logging.NullHandler())
        return
    handler.setFormatter(logging.Formatter('%(asctime)s %(levelname)s %(name)s: %(message)s'))
    logger.addHandler(handler)
    logger.setLevel(logging.WARNING)
