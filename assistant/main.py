from fastapi import FastAPI
from db import get_connection, setup_database
from pydantic import BaseModel
from answer import answer_question

app = FastAPI()
setup_database()

@app.get("/health")
def health():
    with get_connection() as conn:
        conn.execute("SELECT 1")
    return {"status": "ok", "database": "connected"}

class Question(BaseModel):
    question: str

@app.post("/ask")
def ask(body: Question):
    return answer_question(body.question)