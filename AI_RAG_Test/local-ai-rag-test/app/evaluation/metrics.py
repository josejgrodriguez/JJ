# app/evaluation/metrics.py
import json
from app.llm import generate_structured_response

# --- 1. Retrieval Metrics (Deterministic) ---

def recall_at_k(retrieved_ids: list[str], relevant_ids: set[str], k: int = 5) -> float:
    if not relevant_ids:
        return 1.0
    top_k = set(retrieved_ids[:k])
    return round(len(top_k & relevant_ids) / len(relevant_ids), 4)

def precision_at_k(retrieved_ids: list[str], relevant_ids: set[str], k: int = 5) -> float:
    top_k = retrieved_ids[:k]
    if not top_k:
        return 0.0
    hits = sum(1 for doc_id in top_k if doc_id in relevant_ids)
    return round(hits / len(top_k), 4)

def reciprocal_rank(retrieved_ids: list[str], relevant_ids: set[str]) -> float:
    for idx, doc_id in enumerate(retrieved_ids, start=1):
        if doc_id in relevant_ids:
            return round(1.0 / idx, 4)
    return 0.0

# --- 2. Context Relevance (Deterministic + LLM-as-a-Judge) ---

def context_relevance(question: str, retrieved_docs: list[dict], relevant_ids: set[str]) -> float:
    """Measures the proportion of retrieved chunks that belong to ground-truth relevant documents."""
    if not retrieved_docs:
        return 1.0 if not relevant_ids else 0.0
    relevant_chunks = sum(1 for d in retrieved_docs if d["document_id"] in relevant_ids)
    return round(relevant_chunks / len(retrieved_docs), 4)

# --- 3. Citation Accuracy & Hallucination Rate (Groundedness Check) ---

def citation_accuracy(evidence: list[dict], retrieved_ids: list[str], tools_called: list[str]) -> float:
    """Checks if every cited source in evidence actually exists in retrieved docs or called tools."""
    if not evidence:
        return 1.0
    valid_sources = set(retrieved_ids) | set(tools_called)
    valid_count = 0
    for item in evidence:
        src = item.get("source", "")
        if any(v in src for v in valid_sources):
            valid_count += 1
    return round(valid_count / len(evidence), 4)

def hallucination_rate(answer: str, evidence: list[dict], context_docs: list[dict], tool_results: dict) -> float:
    """Uses local Gemma as an LLM-as-a-Judge to verify if claims are strictly supported by context/tools."""
    judge_system = """You are a strict factual auditor. Verify whether the ANSWER and EVIDENCE are 100% supported by the CONTEXT and TOOL_RESULTS.
Return ONLY valid JSON:
{
  "total_claims": integer,
  "unsupported_claims": integer
}"""
    judge_user = f"""CONTEXT:
{json.dumps([{"id": d["document_id"], "text": d["content"]} for d in context_docs], indent=2)}

TOOL_RESULTS:
{json.dumps(tool_results, indent=2)}

ANSWER:
{answer}

EVIDENCE:
{json.dumps(evidence, indent=2)}"""

    try:
        res = generate_structured_response(judge_system, judge_user)
        parsed = json.loads(res["content"])
        total = max(1, int(parsed.get("total_claims", 1)))
        unsupported = max(0, int(parsed.get("unsupported_claims", 0)))
        return round(min(1.0, unsupported / total), 4)
    except Exception:
        return -1.0  # Indicates judge parsing failure
