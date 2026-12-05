import os  # lets us list files and build file paths
import chromadb  # the vector database that stores our chunks
import ollama  # talks to the Ollama app on your computer (no torch needed)

DOCS_FOLDER = 'docs'  # folder that contains our text documents
DB_FOLDER = 'chroma_db'  # folder where the vector database is saved
EMBED_MODEL = 'nomic-embed-text'  # embedding model that Ollama runs for us
CHUNK_SIZE = 500  # maximum characters in one chunk
CHUNK_OVERLAP = 100  # characters shared between neighbouring chunks


def split_into_chunks(text, size, overlap):  # cuts one long text into small pieces
    chunks = []  # list that will collect the pieces
    start = 0  # where the current chunk begins
    while start < len(text):  # loop until we reach the end of the text
        end = start + size  # where the current chunk ends
        chunks.append(text[start:end])  # cut out the piece and save it
        if end >= len(text):  # if this piece reached the end of the text
            break  # we are done
        start = end - overlap  # step forward, but back up a little to create the overlap
    return chunks  # hand the pieces back


client = chromadb.PersistentClient(path=DB_FOLDER)  # open (or create) the database folder
try:  # try to delete an old collection so re-running does not make duplicates
    client.delete_collection('company_docs')  # delete it if it exists
except Exception:  # if it did not exist, an error appears
    pass  # that is fine, continue
collection = client.create_collection(  # create a fresh, empty collection
    'company_docs',  # the collection name
    embedding_function=None,  # we supply our own vectors, so Chroma must not load its built-in embedder
    metadata={'hnsw:space': 'cosine'},  # compare vectors by cosine similarity (best for text)
)

all_chunks = []  # text of every chunk from every file
all_ids = []  # a unique id for every chunk
all_meta = []  # extra info (source file name) for every chunk

for filename in os.listdir(DOCS_FOLDER):  # go through every file in docs
    if not filename.endswith('.txt'):  # skip anything that is not a text file
        continue  # jump to the next file
    path = os.path.join(DOCS_FOLDER, filename)  # build the full path, e.g. docs/refund_policy.txt
    with open(path, 'r', encoding='utf-8') as f:  # open the file for reading
        text = f.read()  # read the whole file into one string
    chunks = split_into_chunks(text, CHUNK_SIZE, CHUNK_OVERLAP)  # cut it into chunks
    for i, chunk in enumerate(chunks):  # loop over chunks with a counter i
        all_chunks.append(chunk)  # save the chunk text
        all_ids.append(f'{filename}-{i}')  # unique id such as refund_policy.txt-0
        all_meta.append({'source': filename})  # remember which file the chunk came from

print(f'Created {len(all_chunks)} chunks. Creating embeddings...')  # progress message
texts_to_embed = ['search_document: ' + c for c in all_chunks]  # nomic works best with this prefix on documents
embeddings = ollama.embed(model=EMBED_MODEL, input=texts_to_embed)['embeddings']  # Ollama turns each chunk into a vector

collection.add(  # save everything into the vector database
    ids=all_ids,  # the unique ids
    documents=all_chunks,  # the original chunk texts (without the prefix)
    embeddings=embeddings,  # the vectors used for similarity search
    metadatas=all_meta,  # the source file names
)
print('Done! Knowledge base is ready.')  # success message