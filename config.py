import os
from os import getenv
from dotenv import load_dotenv 

load_dotenv()

API_URL = os.getenv("API_URL")
DB_URL = os.getenv("DB_URL")
TABLE_NAME = os.getenv("TABLE_NAME")
