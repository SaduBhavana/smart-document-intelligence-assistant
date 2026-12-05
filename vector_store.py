import chromadb

# 1. Create a persistent ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")

# 2. Create a collection
collection=client.get_or_create_collection(name="smart_documents")

# 3. Print collection details
print("Collection created successfully!")
print("Collection name:", collection.name)
print("Number of stored documents:", collection.count())
