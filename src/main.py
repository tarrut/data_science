from utils.config import load_config
from utils.logger import get_logger

def main() -> None:
    logger = get_logger(__name__)
    logger.info("The app is started")
    logger.error("This is not working!")
    logger.debug("?")

    cfg = load_config()
    db_config = cfg.db
    logger.info(f"the db key is {db_config.key}")
    logger.info(f"More configuration files: {cfg.data.batch_size}")

if __name__ == "__main__":
    main()