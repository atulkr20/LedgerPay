from pathlib import Path
import os
import psycopg
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")
load_dotenv(Path(__file__).resolve().parent.parent / ".env", override=False)

def get_connection():
    return psycopg.connect(os.getenv("RAG_DB_URL"))

def setup_database():
    with get_connection() as conn:
        conn.execute("CREATE EXTENSION IF NOT EXISTS vector") 
        conn.execute("""
            CREATE TABLE IF NOT EXISTS chunks (
            id SERIAL PRIMARY KEY,
            source TEXT,
            content TEXT,
            embedding vector(768),
            search tsvector GENERATED ALWAYS AS (to_tsvector('english', content)) STORED)
            """)