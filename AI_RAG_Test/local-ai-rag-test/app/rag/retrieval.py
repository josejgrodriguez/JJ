from app.rag.ingestion import get_collection
from app.rag.embeddings import get_embedding

def retrieve_documents(
    query: str,
    top_k: int = 5,
    similarity_threshold: float = 0.35,
    active_only: bool = True
) -> list[dict]:
    collection = get_collection()
    if collection.count() == 0:
        return []

    where_filter = {"status": "ACTIVE"} if active_only else None
    results = collection.query(
        query_embeddings=[get_embedding(query)],
        n_results=min(top_k, collection.count()),
        where=where_filter
    )

    retrieved = []
    for i in range(len(results["ids"][0])):
        distance = results["distances"][0][i]
        similarity = 1.0 - distance
        if similarity >= similarity_threshold:
            retrieved.append({
                "chunk_id": results["ids"][0][i],
                "document_id": results["metadatas"][0][i].get("document_id", "UNKNOWN"),
                "metadata": results["metadatas"][0][i],
                "content": results["documents"][0][i],
                "score": round(similarity, 4)
            })
    return retrieved
