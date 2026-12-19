from app.llm import generate_structured_response
import json

def test_llm_returns_valid_json():
    res = generate_structured_response("Return JSON with key 'ok': true.", "Test")
    parsed = json.loads(res["content"])
    assert parsed.get("ok") is True
