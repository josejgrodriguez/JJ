from app.mcp_fake.schemas import TOOL_SCHEMAS
from app.mcp_fake import tools

TOOL_REGISTRY = {
    "get_shipment": tools.get_shipment,
    "calculate_sla": tools.calculate_sla,
    "get_inventory": tools.get_inventory,
    "get_customer": tools.get_customer,
    "create_incident": tools.create_incident,
}

def list_tools() -> list[dict]:
    return TOOL_SCHEMAS

def execute_tool(name: str, arguments: dict, authorized: bool = False) -> dict:
    if name not in TOOL_REGISTRY:
        return {"error": "UNKNOWN_TOOL", "tool": name}
    if name == "create_incident":
        arguments = {**arguments, "authorized": authorized}
    try:
        return TOOL_REGISTRY[name](**arguments)
    except TypeError as e:
        return {"error": "MALFORMED_ARGUMENTS", "details": str(e)}
