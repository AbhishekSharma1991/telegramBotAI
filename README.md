Telegram GenAI Bot using RAG

How to run ->>>
git clone ...
cd Telegram_Bot
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
ollama pull mistral
python ingest.py
python bot.py

Models used ->>>
Embedding model:
all-MiniLM-L6-v2

LLM:
Ollama + Mistral

Database:
SQLite