from fastapi import FastAPI
from db import get_connection, setup_database

app = FastAPI()
setup_database()

@app.get("/health")
def health():
    with get_connection() as conn:
        conn.execute("SELECT 1")
    return {"status": "ok", "database": "connected"}