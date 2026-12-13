"""Small MySQL/SQLite compatibility layer for StockStory."""
import os
import sqlite3
from contextlib import contextmanager

from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, '.env'))
DB_ENGINE = os.getenv('DB_ENGINE', 'mysql').strip().lower()
SQLITE_PATH = os.getenv('SQLITE_PATH', 'stockstory.db')
if DB_ENGINE not in {'mysql', 'sqlite'}:
    raise RuntimeError("DB_ENGINE harus 'mysql' atau 'sqlite'")


class Cursor:
    def __init__(self, cursor):
        self.cursor = cursor

    def execute(self, sql, params=()):
        if DB_ENGINE == 'sqlite':
            sql = sql.replace('INSERT IGNORE', 'INSERT OR IGNORE').replace('%s', '?')
        self.cursor.execute(sql, params)
        return self

    def __getattr__(self, name):
        return getattr(self.cursor, name)

    def fetchone(self):
        row = self.cursor.fetchone()
        return dict(row) if DB_ENGINE == 'sqlite' and row is not None else row

    def fetchall(self):
        rows = self.cursor.fetchall()
        return [dict(row) for row in rows] if DB_ENGINE == 'sqlite' else rows

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.cursor.close()


class Connection:
    def __init__(self, conn):
        self.conn = conn

    def cursor(self):
        return Cursor(self.conn.cursor())

    def __getattr__(self, name):
        return getattr(self.conn, name)

    def __enter__(self):
        self.conn.__enter__()
        return self

    def __exit__(self, *args):
        return self.conn.__exit__(*args)


def get_db_config(include_db=True):
    config = {'host': os.getenv('DB_HOST', '127.0.0.1'), 'port': int(os.getenv('DB_PORT', 3306)),
              'user': os.getenv('DB_USER', 'root'), 'password': os.getenv('DB_PASSWORD', ''),
              'charset': 'utf8mb4', 'cursorclass': None, 'autocommit': True}
    db_name = os.getenv('DB_NAME', '').strip()
    if include_db:
        if not db_name:
            raise RuntimeError('DB_NAME harus diatur di file .env')
        config['database'] = db_name
    return config


def get_connection(include_db=True):
    if DB_ENGINE == 'sqlite':
        path = SQLITE_PATH if os.path.isabs(SQLITE_PATH) else os.path.join(BASE_DIR, SQLITE_PATH)
        conn = sqlite3.connect(path)
        conn.row_factory = sqlite3.Row
        return Connection(conn)
    import pymysql
    import pymysql.cursors
    config = get_db_config(include_db)
    config['cursorclass'] = pymysql.cursors.DictCursor
    return Connection(pymysql.connect(**config))


@contextmanager
def query_db(sql, params=(), fetch='all'):
    with get_connection() as conn, conn.cursor() as cursor:
        cursor.execute(sql, params)
        yield cursor.fetchone() if fetch == 'one' else cursor.fetchall() if fetch == 'all' else cursor
