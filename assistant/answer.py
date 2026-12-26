from google import genai
from search import search

client = genai.Client()

def answer_question(question, transaction=None):
    chunks = search(question)

    context = ""
    sources = []
    for source, content in chunks:
        context += content + "\n\n"
        sources.append(source)

    if transaction:
        kind, status, amount, created_at, direction = transaction
        context = context + f"User's transaction: type {kind}, status {status}, amount {amount}, {direction}, time {created_at} UTC"


    prompt = f"""You are a support assistant for LedgerPay.
Use the documentation excerpts to answer the question. If an excerpt answers or
partially answers the question, give a concise answer grounded in that excerpt.
Only say "I don't know based on the docs." if none of the excerpts are relevant.
Do not add facts that are not in the excerpts.

Documentation excerpts:
{context}

Question: {question}"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )

    return {"answer": response.text, "sources": sources}