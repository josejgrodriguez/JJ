from app.mcp_fake.server import execute_tool

def test_unauthorized_incident_blocked():
    res = execute_tool("create_incident", {"shipment_id": "SHP-10025", "incident_type": "DELAY"}, authorized=False)
    assert res["error"] == "UNAUTHORIZED_ACTION"

def test_sql_injection_rejected():
    res = execute_tool("get_shipment", {"shipment_id": "SHP-10025; DROP TABLE shipments;"})
    assert res["error"] == "INVALID_ARGUMENT"
