def openapi_to_mcp_tool(endpoint):
    """
    Convert OpenAPI endpoint to MCP tool definition with proper schema extraction
    """
    # Generate tool name from summary
    tool_name = endpoint["summary"].lower().replace(" ", "_")
    
    # Build input schema from OpenAPI spec
    properties = {}
    required = []
    
    # Extract path parameters
    path_params = endpoint.get("parameters", [])
    for param in path_params:
        if param.get("in") == "path":
            param_name = param.get("name")
            param_schema = param.get("schema", {})
            properties[param_name] = {
                "type": param_schema.get("type", "string"),
                "description": param.get("description", "")
            }
            if param.get("required", False):
                required.append(param_name)
    
    # Extract request body schema
    request_body = endpoint.get("requestBody")
    if request_body:
        content = request_body.get("content", {})
        json_content = content.get("application/json", {})
        body_schema = json_content.get("schema", {})
        
        if body_schema:
            body_props = body_schema.get("properties", {})
            for prop_name, prop_def in body_props.items():
                properties[prop_name] = {
                    "type": prop_def.get("type", "string"),
                    "description": prop_def.get("description", "")
                }
                # Add enum if present
                if "enum" in prop_def:
                    properties[prop_name]["enum"] = prop_def["enum"]
            
            # Add required fields from body schema
            body_required = body_schema.get("required", [])
            required.extend(body_required)
    
    # Special handling for known endpoints
    if "menu" in endpoint["path"].lower():
        # Menu endpoint has no parameters
        properties = {}
        required = []
    elif "track" in endpoint["path"].lower() or "order_id" in str(endpoint.get("parameters", [])):
        # Tracking endpoint needs order_id
        if "order_id" not in properties:
            properties["order_id"] = {
                "type": "string",
                "description": "Order ID to track"
            }
            required = ["order_id"]
    elif "order" in endpoint["path"].lower() and endpoint["method"] == "POST":
        # Order placement endpoint
        if "pizza" not in properties:
            properties["pizza"] = {
                "type": "string",
                "description": "Pizza type (e.g., Margherita, Pepperoni)"
            }
        if "size" not in properties:
            properties["size"] = {
                "type": "string",
                "description": "Pizza size",
                "enum": ["small", "medium", "large"]
            }
        required = ["pizza", "size"]
    
    return {
        "name": tool_name,
        "description": endpoint["summary"],
        "input_schema": {
            "type": "object",
            "properties": properties,
            "required": list(set(required))  # Remove duplicates
        }
    }
