from google import genai
from search import search

client = genai.Client()

def answer_question(question):
    chunks = search(question)

    context = ""
    sources = []
    for source, content in chunks:
        context += content + "\n\n"
        sources.append(source)


    prompt = f"""You are a support assistant for LedgerPay. Answer using only the context below.
    If the answer is not in the context, say "I don't know based on the docs."
    
    Context:
    {context}

Question: {question}"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )

    return {"answer": response.text, "sources": sources}