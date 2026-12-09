"""
Database connection helper for StockStory using PyMySQL and python-dotenv.
"""
import os

import pymysql
import pymysql.cursors
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, '.env'))


def get_db_config(include_db=True):
    """Return MySQL connection parameters loaded from environment variables."""
    config = {
        'host': os.getenv('DB_HOST', '127.0.0.1'),
        'port': int(os.getenv('DB_PORT', 3306)),
        'user': os.getenv('DB_USER', 'root'),
        'password': os.getenv('DB_PASSWORD', ''),
        'charset': 'utf8mb4',
        'cursorclass': pymysql.cursors.DictCursor,
        'autocommit': True,
    }
    if include_db:
        db_name = os.getenv('DB_NAME', '').strip()
        if not db_name:
            raise RuntimeError('DB_NAME harus diatur di file .env')
        config['database'] = db_name
    return config


def get_connection(include_db=True):
    """Create and return a PyMySQL connection with DictCursor and autocommit=True."""
    return pymysql.connect(**get_db_config(include_db=include_db))
