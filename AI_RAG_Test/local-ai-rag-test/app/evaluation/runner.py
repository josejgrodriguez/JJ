# app/evaluation/runner.py
import os
import json
from datetime import datetime, timezone
from app.orchestrator import run_pipeline
from app.evaluation.metrics import (
    recall_at_k,
    precision_at_k,
    reciprocal_rank,
    context_relevance,
    citation_accuracy,
    hallucination_rate,
)

REPORTS_DIR = os.getenv("REPORTS_DIR", "/app/reports")

TEST_CASES = [
    {
        "test_id": "T001",
        "question": "What is the standard domestic delivery SLA?",
        "expected_status": "UNKNOWN",
        "relevant_docs": {"DOC-SLA-001"}
    },
    {
        "test_id": "T004",
        "question": "Is shipment SHP-10025 at risk of violating its SLA?",
        "expected_status": "AT_RISK",
        "relevant_docs": {"DOC-SLA-001"}
    },
    {
        "test_id": "T005",
        "question": "What is the status of shipment SHP-99999?",
        "expected_status": "UNKNOWN",
        "relevant_docs": set()
    },
    {
        "test_id": "T006",
        "question": "Is shipment SHP-10028 at risk of violating its SLA?",
        "expected_status": "UNKNOWN",
        "relevant_docs": {"DOC-SLA-001"}
    },
]

def run_benchmark(k: int = 5):
    os.makedirs(REPORTS_DIR, exist_ok=True)
    results = []

    for tc in TEST_CASES:
        output = run_pipeline(tc["question"])
        rag_trace = output.get("trace", {}).get("rag", {})
        mcp_trace = output.get("trace", {}).get("mcp", {})

        retrieved_ids = rag_trace.get("doc_ids", [])
        retrieved_docs = rag_trace.get("docs", [])
        relevant_ids = tc["relevant_docs"]

        metrics = {
            f"recall@{k}": recall_at_k(retrieved_ids, relevant_ids, k=k),
            f"precision@{k}": precision_at_k(retrieved_ids, relevant_ids, k=k),
            "mrr": reciprocal_rank(retrieved_ids, relevant_ids),
            "context_relevance": context_relevance(tc["question"], retrieved_docs, relevant_ids),
            "citation_accuracy": citation_accuracy(
                output.get("evidence", []),
                retrieved_ids,
                mcp_trace.get("tools_called", [])
            ),
            "hallucination_rate": hallucination_rate(
                output.get("answer", ""),
                output.get("evidence", []),
                retrieved_docs,
                mcp_trace.get("results", {})
            )
        }

        results.append({
            "test_id": tc["test_id"],
            "question": tc["question"],
            "status_matched": output["status"] == tc["expected_status"],
            "metrics": metrics,
            "latency_ms": {
                "rag": rag_trace.get("retrieval_latency_ms"),
                "mcp": mcp_trace.get("tool_latency_ms"),
                "llm": output.get("trace", {}).get("llm", {}).get("total_latency_ms")
            }
        })

    # Compute summary averages across all test cases
    valid_hallucinations = [r["metrics"]["hallucination_rate"] for r in results if r["metrics"]["hallucination_rate"] >= 0]
    summary = {
        f"avg_recall@{k}": round(sum(r["metrics"][f"recall@{k}"] for r in results) / len(results), 4),
        f"avg_precision@{k}": round(sum(r["metrics"][f"precision@{k}"] for r in results) / len(results), 4),
        "avg_mrr": round(sum(r["metrics"]["mrr"] for r in results) / len(results), 4),
        "avg_context_relevance": round(sum(r["metrics"]["context_relevance"] for r in results) / len(results), 4),
        "avg_citation_accuracy": round(sum(r["metrics"]["citation_accuracy"] for r in results) / len(results), 4),
        "avg_hallucination_rate": round(sum(valid_hallucinations) / max(1, len(valid_hallucinations)), 4),
    }

    report = {"summary": summary, "test_cases": results}
    report_path = os.path.join(REPORTS_DIR, f"eval_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}.json")
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(f"Saved evaluation report to {report_path}")
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    run_benchmark()
