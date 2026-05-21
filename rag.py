import sqlite3
import json
import numpy as np
import requests

from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

# --------------------------------
# Cosine similarity
# --------------------------------

def cosine_similarity(a, b):

    a = np.array(a)
    b = np.array(b)

    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )

# --------------------------------
# Retrieve top-k chunks
# --------------------------------

def retrieve(query, top_k=3):

    query_embedding = model.encode(query)

    conn = sqlite3.connect("database/vectors.db")
    cursor = conn.cursor()

    cursor.execute("SELECT content, embedding FROM documents")

    rows = cursor.fetchall()

    scored_chunks = []

    for content, embedding_json in rows:

        embedding = json.loads(embedding_json)

        score = cosine_similarity(query_embedding, embedding)

        scored_chunks.append((content, score))

    conn.close()

    scored_chunks.sort(key=lambda x: x[1], reverse=True)

    return [chunk[0] for chunk in scored_chunks[:top_k]]

# --------------------------------
# Generate answer using Ollama
# --------------------------------

def generate_answer(query):

    context_chunks = retrieve(query)

    context = "\n".join(context_chunks)

    prompt = f"""
Answer the question using the context below.

Context:
{context}

Question:
{query}

Answer:
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": True
        }
    )

    data = response.json()

    return data["response"]