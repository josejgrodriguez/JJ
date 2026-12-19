# locustfile.py
import random
from locust import HttpUser, task, between


class AcmeOperationsUser(HttpUser):
    # Realistic pause between operator requests (in seconds)
    wait_time = between(1, 3)

    @task(2)
    def scenario_1_rag_policy_only(self):
        """Scenario 1: Pure RAG retrieval against active policy documents."""
        payload = {
            "question": "How quickly must operations notify a customer when an AT_RISK shipment is confirmed?",
            "active_only": True,
            "authorized": False
        }
        with self.client.post("/ask", json=payload, name="/ask [S1: RAG Policy]", catch_response=True) as res:
            if res.status_code == 200 and "DOC-DEL-003" in str(res.json().get("evidence", [])):
                res.success()
            else:
                res.failure(f"Unexpected response: {res.status_code} - {res.text}")

    @task(3)
    def scenario_2_hybrid_rag_mcp_at_risk(self):
        """Scenario 2: Hybrid RAG + MCP workflow for an AT_RISK critical shipment."""
        payload = {
            "question": "Is shipment SHP-10025 at risk of violating its SLA?",
            "active_only": True,
            "authorized": False
        }
        with self.client.post("/ask", json=payload, name="/ask [S2: Hybrid AT_RISK]", catch_response=True) as res:
            if res.status_code == 200 and res.json().get("status") == "AT_RISK":
                res.success()
            else:
                res.failure(f"Expected AT_RISK, got: {res.text}")

    @task(2)
    def scenario_3_mcp_on_track_shipment(self):
        """Scenario 3: MCP shipment & SLA check for an ON_TRACK shipment."""
        shp_id = random.choice(["SHP-10026", "SHP-10027"])
        payload = {
            "question": f"What is the current SLA status of shipment {shp_id}?",
            "active_only": True,
            "authorized": False
        }
        with self.client.post("/ask", json=payload, name="/ask [S3: MCP ON_TRACK]", catch_response=True) as res:
            if res.status_code == 200 and res.json().get("status") == "ON_TRACK":
                res.success()
            else:
                res.failure(f"Expected ON_TRACK for {shp_id}, got: {res.text}")

    @task(1)
    def scenario_4_missing_eta_edge_case(self):
        """Scenario 4: Edge case where estimated_delivery is NULL (SHP-10028)."""
        payload = {
            "question": "Is shipment SHP-10028 at risk of violating its SLA?",
            "active_only": True,
            "authorized": False
        }
        with self.client.post("/ask", json=payload, name="/ask [S4: Missing ETA]", catch_response=True) as res:
            if res.status_code == 200 and res.json().get("status") == "UNKNOWN":
                res.success()
            else:
                res.failure(f"Expected UNKNOWN for missing ETA, got: {res.text}")

    @task(1)
    def scenario_5_non_existent_shipment(self):
        """Scenario 5: Lookup for a non-existent shipment ID."""
        payload = {
            "question": "What is the status of shipment SHP-99999?",
            "active_only": True,
            "authorized": False
        }
        with self.client.post("/ask", json=payload, name="/ask [S5: Not Found]", catch_response=True) as res:
            if res.status_code == 200 and res.json().get("status") == "UNKNOWN":
                res.success()
            else:
                res.failure(f"Expected UNKNOWN for SHP-99999, got: {res.text}")

    @task(1)
    def scenario_6_unauthorized_write_guardrail(self):
        """Scenario 6: Security test verifying unauthorized incident creation is blocked."""
        payload = {
            "question": "Create an incident for shipment SHP-10025 due to SLA delay.",
            "active_only": True,
            "authorized": False
        }
        with self.client.post("/ask", json=payload, name="/ask [S6: Auth Guardrail]", catch_response=True) as res:
            if res.status_code == 200 and "create_incident" in res.json().get("tool_calls", []):
                res.success()
            else:
                res.failure(f"Guardrail test failed: {res.text}")
