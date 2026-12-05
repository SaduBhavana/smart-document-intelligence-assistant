import document_processor
from pdf_processor import pdf_process
from document_processor import document_processor
from embedding_test import generate_embedding
print("Welcome to Smart Document Intelligence Assistant!")
doc_name=input("Enter document name: ")
question=input("Enter your question: ")
print("Document: ",doc_name)
print("Question: ", question)
try:
    #print(document_processor.document_processor(doc_name))
    document_chunks=pdf_process(doc_name)
    embeddings=[generate_embedding(chunk) for chunk in document_chunks]
    print("Generated embeddings for document chunks:")
    for i, embedding in enumerate(embeddings):
        print(f"Chunk {i+1} embedding shape: {embedding.shape}")
    print("length of document chunks: ",len(document_chunks))
except FileNotFoundError:
    print("Document doesnt exist. Please upload valid document")
except Exception as e:
    print(e)