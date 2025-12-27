from mcp_generator.parser import load_openapi, extract_endpoints
from mcp_generator.tool_mapper import openapi_to_mcp_tool
import json
import os

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Correct paths relative to script location
openapi_path = os.path.join(script_dir, "openai", "pizza_openapi.yaml")
output_path = os.path.join(script_dir, "mcp_server", "tools", "generated_tools.json")

# Ensure output directory exists
os.makedirs(os.path.dirname(output_path), exist_ok=True)

spec = load_openapi(openapi_path)
endpoints = extract_endpoints(spec)

tools = [openapi_to_mcp_tool(e) for e in endpoints]

with open(output_path, "w") as f:
    json.dump(tools, f, indent=2)

print("MCP tools generated successfully!")
print(f"Output saved to: {output_path}")
