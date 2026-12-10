import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL")
    


def get_db():
    conn = psycopg2.connect(DATABASE_URL)

    try:
        yield conn
    finally:
        conn.close()

