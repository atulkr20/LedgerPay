from db import get_connection
from ingest import embed

def vector_search(conn, question):
    vector = embed(f"task: question answering | query: {question}")
    return conn.execute(
        "SELECT source, content FROM chunks ORDER BY embedding <=> %s::vector LIMIT 3",
        (str(vector),),
    ).fetchall()

def keyword_search(conn, question):
    words = " or ".join(question.split())
    return conn.execute(
        """"
        SELECT source, content FROM chunks
        WHERE search @@ websearch_to_tsquery('english', %s)
        ORDER BY ts_rank(search, websearch_to_tsquery('english', %s)) DESC
        LIMIT 3
        """,
        (words, words),
    ).fetchall()

def search(question):
    scores = {}
    with get_connection() as conn:
        for results in [vector_search(conn, question), keyword_search(conn, question)]:
            for position, row in enumerate(results):
                scores[row] = scores.get(row, 0) + 1 / (60 + position)
    best = sorted(scores, key=scores.get, reverse=True)
    return best[:3]

if __name__ == "__main__":
    for source, content in search("Can i retry a failed payment?"):
        print(source, "->", content.splitlines()[0])