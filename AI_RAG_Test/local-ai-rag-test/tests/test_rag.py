from app.rag.ingestion import ingest_all
from app.rag.retrieval import retrieve_documents

def test_active_policy_filtering():
    ingest_all()
    docs = retrieve_documents("What is the SLA for domestic shipments?", active_only=True)
    doc_ids = [d["document_id"] for d in docs]
    assert "DOC-SLA-001" in doc_ids
    assert "DOC-SLA-OLD" not in doc_ids
