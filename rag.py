import chromadb  # to read from our vector database
import ollama  # to create embeddings and to talk to the Llama model

EMBED_MODEL = 'nomic-embed-text'  # must be the same embedding model used in ingest.py
LLM_MODEL = 'llama3.2'  # the model that writes the final answer

client = chromadb.PersistentClient(path='chroma_db')  # open the database created by ingest.py
collection = client.get_collection('company_docs', embedding_function=None)  # load our collection, no built-in embedder


def ask(question):  # takes a question, returns (answer, sources)
    q_vector = ollama.embed(model=EMBED_MODEL, input=['search_query: ' + question])['embeddings']  # turn the question into a vector
    results = collection.query(query_embeddings=q_vector, n_results=3)  # find the 3 most similar chunks
    chunks = results['documents'][0]  # the 3 chunk texts (index 0 = our single question)
    sources = [m['source'] for m in results['metadatas'][0]]  # the file names those chunks came from

    context = ''  # empty text that we fill with the retrieved chunks
    for chunk in chunks:  # go through each retrieved chunk
        context += chunk + '\n\n'  # add it to the context with a blank line after it

    prompt = f'''You are a helpful assistant for BrewBuddy Coffee.
Answer the question using ONLY the context below.
If the answer is not in the context, say: I could not find that in the documents.

Context:
{context}

Question: {question}

Answer:'''  # instructions + retrieved context + question sent to the LLM

    response = ollama.chat(  # send the prompt to the local Llama model
        model=LLM_MODEL,  # which model to use
        messages=[{'role': 'user', 'content': prompt}],  # our prompt as a user message
    )
    answer = response['message']['content']  # extract the answer text
    return answer, sources  # give both back to the caller