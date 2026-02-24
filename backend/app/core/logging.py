import logging
import sys

def _setup_logger() -> logging.Logger:
    log = logging.getLogger('flmap')
    if not log.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(logging.Formatter('%(asctime)s [%(levelname)s] %(name)s: %(message)s'))
        log.addHandler(handler)
    log.setLevel(logging.INFO)
    return log

logger = _setup_logger()
