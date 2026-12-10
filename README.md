# RAG Chatbot (free, local)

A chatbot that answers questions from your own documents, using Ollama, ChromaDB and Streamlit.

## Setup
1. Install Python 3.12 and Ollama. Avoid Python 3.14: on Windows, ChromaDB's `grpcio` dependency fails with
   `ImportError: DLL load failed while importing cygrpc: An Application Control policy has blocked this file.`
2. ollama pull llama3.2
3. ollama pull nomic-embed-text
4. Create the virtual environment with Python 3.12 explicitly (a plain `python -m venv` may pick a newer Python on your PATH):

   ```
   C:\Users\<you>\AppData\Local\Programs\Python\Python312\python.exe -m venv venv312
   venv312\Scripts\activate
   python -m pip install -r requirements.txt
   ```

## Run
Make sure Ollama is running (start the Ollama app, or run `ollama serve`), then:

```
venv312\Scripts\activate
python ingest.py
python -m streamlit run app.py
```

Open http://localhost:8501. Press Ctrl+C in the terminal to stop.

Only run `python ingest.py` the first time and whenever files in `docs\` change; otherwise skip it.

To keep the app private to your computer, add `--server.address localhost` to the streamlit command.
