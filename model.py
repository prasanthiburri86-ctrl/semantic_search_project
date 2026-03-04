from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

# Load documents
with open("data/docs.txt", "r") as f:
    documents = [line.strip() for line in f.readlines()]

# Create embeddings
embeddings = model.encode(documents)

# Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings).astype('float32'))

def search(query):
    query_vector = model.encode([query])
    D, I = index.search(np.array(query_vector).astype('float32'), k=1)
    return documents[I[0][0]]