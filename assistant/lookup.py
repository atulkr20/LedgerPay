from pathlib import Path
import os
import psycopg
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")
load_dotenv(Path(__file__).resolve().parent.parent / ".env", override=False)

def find_transaction(transaction_id, user_id):
    with psycopg.connect(os.getenv("LEDGER_DB_URL")) as conn:
        return conn.execute(
            """
            SELECT t.type, t.status, t.amount, t."createdAt", e."entryType"
            FROM "Transaction" t
            JOIN "LedgerEntry" e ON e."transactionId" = t.id
            JOIN "LedgerAccount" a ON a.id = e."ledgerAccountId"
            JOIN "Wallet" w ON w.id = a."walletId"
            WHERE t.id = %s AND w."userId" = %s
            """,
            (transaction_id, user_id),
        ).fetchone()