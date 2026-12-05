# RAG Chatbot (free, local)

A chatbot that answers questions from your own documents, using Ollama, ChromaDB and Streamlit.

## Setup
1. Install Python 3.10+ and Ollama.
2. ollama pull llama3.2
3. ollama pull nomic-embed-text
4. python -m venv venv, then activate it
5. python -m pip install -r requirements.txt

## Run
1. python ingest.py
2. python -m streamlit run app.py