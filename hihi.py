import logging

logging.basicConfig(level= logging.INFO, format = '%(asctime)s - %(levelname)s - %(name)s - %(message)s')


logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

logger.info("this is my first log message")
logger.warning("this is my first warning message")