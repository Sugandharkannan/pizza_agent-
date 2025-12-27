def openapi_to_mcp_tool(endpoint):
    return {
        "name": endpoint["summary"].lower().replace(" ", "_"),
        "description": endpoint["summary"],
        "input_schema": {
            "type": "object",
            "properties": {
                "path_params": {"type": "object"},
                "body": {"type": "object"}
            }
        }
    }
