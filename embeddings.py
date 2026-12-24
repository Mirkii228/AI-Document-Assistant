import requests


def get_embeddings(texts):
    response = requests.post(
        "http://localhost:11434/api/embed",
        json={
            "model": "embeddinggemma",
            "input": texts
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["embeddings"]