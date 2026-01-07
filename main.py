from extraction import extract_data
from transform import clean_product_data
from load import load_data
from utils.logger import logger
from config import API_URL


def main():
    logger.info("===== ETL Pipeline Started =====")

    #Extract
    raw_data = extract_data(API_URL)
    if not raw_data:
        logger.error("Extraction returned no data. Pipeline stopping.")
        return

    #Transform
    transformed_data = clean_product_data(raw_data)
    if not transformed_data:
        logger.error("Transformation returned no data. Pipeline stopping.")
        return

    #Load
    load_data(transformed_data)

    logger.info("===== ETL Pipeline Completed Successfully =====")


if __name__ == "__main__":
    main()