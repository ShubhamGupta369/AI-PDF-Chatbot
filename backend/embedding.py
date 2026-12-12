
from sentence_transformers import SentenceTransformer

# Step 1: Load the pre-trained embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Step 2: Convert text chunks into numerical vectors
def generate_embeddings(text_chunks):

    if not text_chunks:
        return []

    embeddings = model.encode(
        text_chunks,
        convert_to_numpy=True
    )

    return embeddings
