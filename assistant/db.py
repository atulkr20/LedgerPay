import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return psycopg.connect(os.getenv("RAG_DB_URL"))

def setup_database():
    with get_connection() as conn:
        conn.execute("CREATE EXTENSION IF NOT EXISTS vector") 