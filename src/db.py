import mysql.connector
from mysql.connector import Error
from src.config import DB_CONFIG, DB_NAME

def get_connection(with_database=True):
    config = DB_CONFIG.copy()
    if with_database:
        config["database"] = DB_NAME
    try:
        return mysql.connector.connect(**config)
    except Error as exc:
        raise RuntimeError(
            "Could not connect to MySQL. Check that MySQL is running and .env credentials are correct. "
            f"MySQL details: {exc}"
        ) from exc
