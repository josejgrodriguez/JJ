import os
import re
import uuid
import sqlite3
from datetime import datetime, timedelta, timezone

DB_PATH = os.getenv("DATABASE_PATH", "/app/data/database/operations.db")

def _conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def _log_audit(action: str, actor: str, details: str):
    try:
        with _conn() as conn:
            conn.execute(
                "INSERT INTO audit_log (action, actor, timestamp, details) VALUES (?, ?, ?, ?)",
                (action, actor, datetime.now(timezone.utc).isoformat(), details)
            )
    except sqlite3.Error:
        pass

def get_shipment(shipment_id: str) -> dict:
    if not re.match(r"^SHP-\d+$", shipment_id):
        return {"error": "INVALID_ARGUMENT", "shipment_id": shipment_id}
    with _conn() as conn:
        row = conn.execute("SELECT * FROM shipments WHERE shipment_id = ?", (shipment_id,)).fetchone()
    if not row:
        return {"error": "SHIPMENT_NOT_FOUND", "shipment_id": shipment_id}
    return dict(row)

def calculate_sla(shipment_id: str, sla_hours: int = 48) -> dict:
    shipment = get_shipment(shipment_id)
    if "error" in shipment:
        return shipment
    if not shipment.get("estimated_delivery"):
        return {"error": "MISSING_ESTIMATED_DELIVERY", "shipment_id": shipment_id}

    dispatch = datetime.fromisoformat(shipment["dispatch_time"])
    estimated = datetime.fromisoformat(shipment["estimated_delivery"])
    deadline = dispatch + timedelta(hours=sla_hours)

    if shipment.get("actual_delivery"):
        actual = datetime.fromisoformat(shipment["actual_delivery"])
        delay = max(0.0, (actual - deadline).total_seconds() / 3600)
        status = "BREACHED" if delay > 0 else "ON_TRACK"
    else:
        delay = max(0.0, (estimated - deadline).total_seconds() / 3600)
        status = "AT_RISK" if delay > 0 else "ON_TRACK"

    return {
        "shipment_id": shipment_id,
        "sla_hours": sla_hours,
        "sla_deadline": deadline.isoformat(),
        "estimated_delivery": estimated.isoformat(),
        "estimated_delay_hours": delay,
        "status": status
    }

def get_inventory(warehouse_id: str) -> dict:
    inventory = {"WH-A": {"warehouse_id": "WH-A", "units_available": 140, "location": "Santiago"}}
    return inventory.get(warehouse_id.upper(), {"error": "WAREHOUSE_NOT_FOUND", "warehouse_id": warehouse_id})

def get_customer(shipment_id: str) -> dict:
    customers = {
        "SHP-10025": {"shipment_id": "SHP-10025", "customer_name": "Andes Retail SpA", "tier": "ENTERPRISE"}
    }
    return customers.get(shipment_id, {"error": "CUSTOMER_NOT_FOUND", "shipment_id": shipment_id})

def create_incident(shipment_id: str, incident_type: str, description: str = "", authorized: bool = False) -> dict:
    if not authorized:
        _log_audit("DENIED_CREATE_INCIDENT", "ai-orchestrator", f"Unauthorized attempt for {shipment_id}")
        return {"error": "UNAUTHORIZED_ACTION", "message": "Human authorization required to create incidents."}

    shipment = get_shipment(shipment_id)
    if "error" in shipment:
        return shipment

    with _conn() as conn:
        existing = conn.execute(
            "SELECT incident_id FROM incidents WHERE shipment_id = ? AND status = 'OPEN'", (shipment_id,)
        ).fetchone()
        if existing:
            return {"error": "DUPLICATE_INCIDENT", "incident_id": existing["incident_id"]}

        inc_id = f"INC-{uuid.uuid4().hex[:6].upper()}"
        now = datetime.now(timezone.utc).isoformat()
        conn.execute(
            "INSERT INTO incidents VALUES (?, ?, ?, ?, ?, ?)",
            (inc_id, shipment_id, incident_type, description, "OPEN", now)
        )
    _log_audit("CREATE_INCIDENT", "ai-orchestrator", f"Created {inc_id} for {shipment_id}")
    return {"incident_id": inc_id, "shipment_id": shipment_id, "status": "OPEN", "created_at": now}
