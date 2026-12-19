import os
import time
import ollama

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://ollama:11434")
LLM_MODEL = os.getenv("LLM_MODEL", "gemma4:e4b")
client = ollama.Client(host=OLLAMA_URL)

def generate_structured_response(system_prompt: str, user_prompt: str, model: str = LLM_MODEL) -> dict:
    start = time.perf_counter()
    response = client.chat(
        model=model,
        format="json",
        options={"temperature": 0.0},
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )
    elapsed_ms = round((time.perf_counter() - start) * 1000, 2)
    return {
        "content": response["message"]["content"],
        "metrics": {
            "total_latency_ms": elapsed_ms,
            "output_tokens": response.get("eval_count", 0)
        }
    }
