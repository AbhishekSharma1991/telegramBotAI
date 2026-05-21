import os
import sqlite3
import json

from sentence_transformers import SentenceTransformer

# ----------------------------
# Load embedding model
# ----------------------------

model = SentenceTransformer("all-MiniLM-L6-v2")

# ----------------------------
# SQLite setup
# ----------------------------

conn = sqlite3.connect("database/vectors.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT,
    embedding TEXT
)
""")

# ----------------------------
# Read markdown files
# ----------------------------

folder = "knowledge_base"

for filename in os.listdir(folder):

    path = os.path.join(folder, filename)

    with open(path, "r", encoding="utf-8") as f:

        text = f.read()

    # Simple chunking
    chunks = text.split("\n\n")

    for chunk in chunks:

        chunk = chunk.strip()

        if not chunk:
            continue

        embedding = model.encode(chunk).tolist()

        cursor.execute(
            "INSERT INTO documents (content, embedding) VALUES (?, ?)",
            (chunk, json.dumps(embedding))
        )

conn.commit()
conn.close()

print("Documents embedded successfully.")