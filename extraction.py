import requests
from utils.logger import logger

def extract_data(api_url):
    
    try:
        logger.info("Extracting data from API....")
        response = requests.get(api_url)
        response.raise_for_status()

        data = response.json()

        logger.info(f"Successfully extracted {len (data)} records.")

        return data 
    except Exception as e:
        logger.error(f"Exctraction error: {e}")
        return None
    

    