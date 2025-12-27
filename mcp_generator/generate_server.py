from parser import load_openapi, extract_endpoints
from tool_mapper import openapi_to_mcp_tool
import json

spec = load_openapi("../openapi/pizza_openapi.yaml")
endpoints = extract_endpoints(spec)

tools = [openapi_to_mcp_tool(e) for e in endpoints]

with open("../mcp_server/tools/generated_tools.json", "w") as f:
    json.dump(tools, f, indent=2)

print("✅ MCP tools generated successfully")
