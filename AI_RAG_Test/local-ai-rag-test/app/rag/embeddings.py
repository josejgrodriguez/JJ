import os
import ollama

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://ollama:11434")
EMBED_MODEL = os.getenv("EMBEDDING_MODEL", "all-minilm")
client = ollama.Client(host=OLLAMA_URL)

def get_embedding(text: str) -> list[float]:
    res = client.embed(model=EMBED_MODEL, input=text)
    return res["embeddings"][0]
