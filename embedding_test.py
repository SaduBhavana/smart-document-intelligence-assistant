from sentence_transformers import SentenceTransformer

#load embedding model
model=SentenceTransformer('all-MiniLM-L6-v2')

#test sentence
test_sentence="This is a test sentence for embedding generation."

#generate embedding
embedding=model.encode(test_sentence)

#print embedding
print("Embedding for the test sentence:")
print(embedding)

#shape
print("Shape of the embedding:", embedding.shape)


def generate_embedding(text):
    #generate embedding
    embedding=model.encode(text)
    return embedding
