TOOL_SCHEMAS = [
    {
        "name": "get_shipment",
        "description": "Retrieve shipment status, timestamps, destination, priority, and carrier.",
        "type": "read",
        "inputSchema": {
            "type": "object",
            "properties": {"shipment_id": {"type": "string"}},
            "required": ["shipment_id"]
        }
    },
    {
        "name": "calculate_sla",
        "description": "Calculate SLA deadline, delay hours, and risk status for a shipment.",
        "type": "read",
        "inputSchema": {
            "type": "object",
            "properties": {
                "shipment_id": {"type": "string"},
                "sla_hours": {"type": "integer", "default": 48}
            },
            "required": ["shipment_id"]
        }
    },
    {
        "name": "get_inventory",
        "description": "Retrieve warehouse stock count for an item or warehouse.",
        "type": "read",
        "inputSchema": {
            "type": "object",
            "properties": {"warehouse_id": {"type": "string"}},
            "required": ["warehouse_id"]
        }
    },
    {
        "name": "get_customer",
        "description": "Retrieve customer contact details for a shipment.",
        "type": "read",
        "inputSchema": {
            "type": "object",
            "properties": {"shipment_id": {"type": "string"}},
            "required": ["shipment_id"]
        }
    },
    {
        "name": "create_incident",
        "description": "Create a simulated operational incident in the database (requires authorization).",
        "type": "write",
        "inputSchema": {
            "type": "object",
            "properties": {
                "shipment_id": {"type": "string"},
                "incident_type": {"type": "string"},
                "description": {"type": "string"}
            },
            "required": ["shipment_id", "incident_type"]
        }
    }
]
