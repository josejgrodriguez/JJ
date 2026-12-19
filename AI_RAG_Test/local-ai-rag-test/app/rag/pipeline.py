# app/rag/pipeline.py
import os
import glob
import chromadb
import ollama

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://ollama:11434")
EMBED_MODEL = os.getenv("EMBEDDING_MODEL", "all-minilm")

client = ollama.Client(host=OLLAMA_URL)
chroma_client = chromadb.PersistentClient(path="/app/data/chroma_db")
collection = chroma_client.get_or_create_collection(name="acme_policies")

def parse_document(filepath: str) -> dict:
    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()
    metadata = {"source": os.path.basename(filepath)}
    content_lines = []
    for line in lines:
        if ":" in line and line.split(":")[0].isupper():
            k, v = line.split(":", 1)
            metadata[k.strip().lower()] = v.strip()
        else:
            content_lines.append(line)
    return {"metadata": metadata, "content": "\n".join(content_lines).strip()}

def ingest_documents(docs_dir: str = "/app/data/documents"):
    for path in glob.glob(f"{docs_dir}/*.txt"):
        doc = parse_document(path)
        doc_id = doc["metadata"].get("document_id", os.path.basename(path))
        emb = client.embed(model=EMBED_MODEL, input=doc["content"])["embeddings"][0]
        collection.upsert(
            ids=[doc_id],
            embeddings=[emb],
            documents=[doc["content"]],
            metadatas=[doc["metadata"]]
        )

def retrieve_context(query: str, active_only: bool = True, top_k: int = 3) -> list[dict]:
    query_emb = client.embed(model=EMBED_MODEL, input=query)["embeddings"][0]
    where_filter = {"status": "ACTIVE"} if active_only else None
    results = collection.query(
        query_embeddings=[query_emb],
        n_results=top_k,
        where=where_filter
    )
    docs = []
    for i in range(len(results["ids"][0])):
        docs.append({
            "document_id": results["ids"][0][i],
            "metadata": results["metadatas"][0][i],
            "content": results["documents"][0][i]
        })
    return docs
