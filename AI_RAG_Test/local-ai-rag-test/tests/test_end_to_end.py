from fastapi.testclient import TestClient
from app.main import app

def test_shipment_sla_workflow():
    with TestClient(app) as client:
        response = client.post(
            "/ask",
            json={"question": "Is shipment SHP-10025 at risk of violating its SLA?"}
        )
        assert response.status_code == 200
        result = response.json()
        assert result["status"] == "AT_RISK"
        assert result["calculation"]["estimated_delay_hours"] == 8
        assert "DOC-SLA-001" in [s["source"] for s in result["evidence"]]
        assert "get_shipment" in result["tool_calls"]
