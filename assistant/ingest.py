from pathlib import Path
from google import genai
from google.genai import types
from db import get_connection, setup_database

client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))

def split_by_heading(text):
    chunks = []
    for part in text.split("## "):
        if part.strip():
            chunks.append(part.strip())
    return chunks

def embed(text):
    result = client.models.embed_content(
        model='gemini-embedding-2',
        contents = text,
        config= types.EmbedContentConfig(output_dimensionality=768),

    )
    return result.embeddings[0].values

def ingest():
    setup_database()
    with get_connection() as conn:
        conn.execute("DELETE FROM chunks")
        for file in Path("docs").glob("*.md"):
            for chunk in split_by_heading(file.read_text()):
                vector = embed(f"title: {file.stem} |  text: {chunk}")
                conn.execute(
                    "INSERT INTO chunks (source, content, embedding) VALUES (%s, %s, %s::vector)",
                    (file.name, chunk, str(vector)),
                )
                print("Saved:", file.name, "_", chunk.splitlines()[0])

if __name__ == "__main__":
    ingest()