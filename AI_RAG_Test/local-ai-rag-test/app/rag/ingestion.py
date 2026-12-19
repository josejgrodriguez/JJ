import os
import glob
import chromadb
from app.rag.chunking import chunk_text
from app.rag.embeddings import get_embedding

CHROMA_PATH = os.getenv("CHROMA_PATH", "/app/data/chroma_db")
DOCS_DIR = os.getenv("DOCS_DIR", "/app/data/documents")

def get_collection():
    chroma = chromadb.PersistentClient(path=CHROMA_PATH)
    return chroma.get_or_create_collection(
        name="acme_knowledge_base",
        metadata={"hnsw:space": "cosine"}
    )

def parse_document(filepath: str) -> dict:
    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()
    metadata = {"source": os.path.basename(filepath)}
    body = []
    for line in lines:
        if ":" in line and line.split(":")[0].replace("_", "").isupper():
            k, v = line.split(":", 1)
            metadata[k.strip().lower()] = v.strip()
        else:
            body.append(line)
    return {"metadata": metadata, "content": "\n".join(body).strip()}

def ingest_all(docs_dir: str = DOCS_DIR) -> int:
    collection = get_collection()
    count = 0
    for path in glob.glob(os.path.join(docs_dir, "*.txt")):
        doc = parse_document(path)
        doc_id = doc["metadata"].get("document_id", os.path.basename(path))
        chunks = chunk_text(doc["content"])
        for idx, chunk in enumerate(chunks):
            chunk_id = f"{doc_id}_chunk_{idx}"
            meta = {**doc["metadata"], "chunk_index": idx}
            collection.upsert(
                ids=[chunk_id],
                embeddings=[get_embedding(chunk)],
                documents=[chunk],
                metadatas=[meta]
            )
            count += 1
    return count
