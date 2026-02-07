import logging
import sys

def setup_logger(name="fyp_logger", level=logging.INFO):
    """
    Sets up a simple logger that outputs to console
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Prevent duplicate handlers
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            "[%(asctime)s] [%(levelname)s] %(message)s", "%H:%M:%S"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger

# Example usage:
# logger = setup_logger()
# logger.info("Scraping started...")
# logger.warning("No products found")
# logger.error("Failed to normalize product")
