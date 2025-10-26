from preprocessing.clean_data import run_clean_data
from utils.logger import get_logger
from utils.config import load_config

def main() -> None:
    logger = get_logger(__name__)
    logger.info("The pipeline execution has been started")

    cfg = load_config()
    logger.info("The configuration is working")
    logger.info(f"The chosen db is \"{cfg.db.name}\"")

    addresses = run_clean_data()
    logger.info(f"Adresses have {len(addresses)} rows")

if __name__ == "__main__":
    main()