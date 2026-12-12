
import faiss
import numpy as np


# Step 1: Create FAISS Vector Database
def create_vector_store(embeddings):

    # Convert embeddings into float32 format
    embeddings = np.array(embeddings, dtype="float32")

    # Get vector dimensions
    dimension = embeddings.shape[1]

    # Create FAISS index
    index = faiss.IndexFlatL2(dimension)

    # Store embeddings inside FAISS
    index.add(embeddings)

    return index


# Step 2: Search relevant text chunks
def search_vectors(index, query_embedding, text_chunks, top_k=3):

    # Convert query into float32 format
    query_embedding = np.array(
        [query_embedding], dtype="float32"
    )

    # Search similar vectors
    distances, indices = index.search(query_embedding, top_k)

    results = []

    for i in indices[0]:

        if i != -1:
            results.append(text_chunks[i])

    return results
