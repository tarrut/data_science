from preprocessing.clean_data import run_clean_data
from utils.logger import get_logger

def main() -> None:
    logger = get_logger(__name__)
    logger.info("The pipeline execution has been started")

    addresses = run_clean_data()

if __name__ == "__main__":
    main()