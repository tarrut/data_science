from utils.logger import get_logger

logger = get_logger(__name__)
logger.info("The app is started")
logger.error("This is not working!")
logger.debug("?")