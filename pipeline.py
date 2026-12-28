import logging
import sys

from extract import extract_users
from transform import transform_users
from load import load_users

logging.basicConfig(level=logging.INFO)


def run_pipeline():
    try:
        logging.info("ETL pipeline başlatıldı...")
        raw_users = extract_users()
        cleaned_users = transform_users(raw_users)
        load_users(cleaned_users)
        logging.info("ETL pipeline başarıyla tamamlandı.")
    except Exception as error:
        logging.error(f"Pipeline başarısız oldu: {error}")
        sys.exit(1)


if __name__ == "__main__":
    run_pipeline()