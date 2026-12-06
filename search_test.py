import chromadb
from embedding_test import generate_embedding

client=chromadb.PersistentClient(path="./chroma_db")
collection=client.get_or_create_collection(name="smart_documents")
question = "What is Jev AI?"
embedding = generate_embedding(question)
print("Embedding for the question:")
print(embedding.shape)
results=collection.query(
    query_embeddings=[embedding.tolist()],
    n_results=3
)
print("Results for the question:")
print(results['documents'][0])