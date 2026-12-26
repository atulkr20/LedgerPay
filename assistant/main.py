import os
import jwt
from fastapi import FastAPI, Header, HTTPException
from lookup import find_transaction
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
    transaction_id: str | None = None

def get_user_id(authorization):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing token")
    token = authorization.split(" ")[1]
    try:
        data = jwt.decode(token, os.getenv("JWT_SECRET"), algorithms=["HS256"])
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
    return data["id"]

@app.post("/ask")
def ask(body: Question, authorization: str = Header(None)):
    transaction = None
    if body.transaction_id:
        user_id = get_user_id(authorization)
        transaction = find_transaction(body.transaction_id, user_id)
        if not transaction:
            raise HTTPException(status_code=404, detail="Transaction not found")
    return answer_question(body.question, transaction)