from app.mcp_fake.tools import get_shipment, calculate_sla

def test_shipment_exists():
    res = get_shipment("SHP-10025")
    assert res["shipment_id"] == "SHP-10025"
    assert res["status"] == "IN_TRANSIT"

def test_unknown_shipment():
    res = get_shipment("SHP-99999")
    assert res["error"] == "SHIPMENT_NOT_FOUND"

def test_sla_calculation():
    res = calculate_sla("SHP-10025", 48)
    assert res["status"] == "AT_RISK"
    assert res["estimated_delay_hours"] == 8
