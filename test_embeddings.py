from embeddings import get_embeddings

texts = [
    "I like playing volleyball",
    "Volleyball is my favorite sport",
    "Python is a programming language"
]

vectors = get_embeddings(texts)

print("Total vectors:", len(vectors))
print("Vector size:", len(vectors[0]))
print("First vector:", vectors[0][:10])