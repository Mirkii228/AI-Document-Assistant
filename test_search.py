from embeddings import get_embeddings
from search import cosine_similarity

texts = [
    "I like playing volleyball",
    "Volleyball is my favorite sport",
    "Python is a programming language"
]

vectors = get_embeddings(texts)

score1 = cosine_similarity(vectors[0], vectors[1])
score2 = cosine_similarity(vectors[0], vectors[2])

print("Volleyball vs Volleyball:", score1)
print("Volleyball vs Python:", score2)