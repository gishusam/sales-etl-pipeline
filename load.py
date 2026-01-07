import psycopg2
from psycopg2.extras import execute_values
from utils.logger import logger
from config import DB_URL

TABLE_NAME = "products_staging"

# Define your schema in Python
TABLE_SCHEMA = """
CREATE TABLE IF NOT EXISTS products_staging (
    id INTEGER PRIMARY KEY,
    title TEXT,
    price NUMERIC,
    description TEXT,
    category TEXT,
    image TEXT,
    rating_rate NUMERIC,
    rating_count INTEGER
);
"""

def ensure_table_exists(cursor):
    """Create the table if it does not exist"""
    try:
        cursor.execute(TABLE_SCHEMA)
        logger.info(f"Table '{TABLE_NAME}' is ready.")
    except Exception as e:
        logger.error(f"Error creating table: {e}")
        raise

def load_data(transformed_data: list):
    """Load transformed data into Postgres"""
    if not transformed_data:
        logger.warning("No data to load. Exiting.")
        return

    conn = None
    cursor = None

    try:
        conn = psycopg2.connect(DB_URL)
        cursor = conn.cursor()
        logger.info("Connected to database successfully.")

        # Ensure table exists
        ensure_table_exists(cursor)
        conn.commit()

        # Prepare insert query
        columns = transformed_data[0].keys()
        query = f"""
            INSERT INTO {TABLE_NAME} ({', '.join(columns)})
            VALUES %s
            ON CONFLICT (id) DO UPDATE SET
            {', '.join([f"{col}=EXCLUDED.{col}" for col in columns if col != 'id'])};
        """

        # Convert list of dicts to tuples
        values = [tuple(d[col] for col in columns) for d in transformed_data]

        # Bulk insert
        execute_values(cursor, query, values)
        conn.commit()
        logger.info(f"Loaded {len(transformed_data)} records into '{TABLE_NAME}'.")

    except Exception as e:
        logger.error(f"Error loading data: {e}")
        if conn:
            conn.rollback()
        raise

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
        logger.info("Database connection closed.")
