"""
MCP-Compliant Pizza Server
Exposes menu, order, and tracking as MCP tools
"""
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Dict, Any, Optional, List
from tools.menu import get_menu
from tools.order import place_order
from tools.tracking import track_order
import json
import os

app = FastAPI(
    title="Pizza MCP Server",
    description="MCP-compatible tool server for AI agents",
    version="1.0.0"
)

# Load generated tools schema
TOOLS_SCHEMA_PATH = os.path.join(os.path.dirname(__file__), "tools", "generated_tools.json")

def load_tools_schema() -> List[Dict]:
    """Load MCP tool definitions from generated JSON"""
    try:
        with open(TOOLS_SCHEMA_PATH, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        # Fallback to manual definitions if generated file doesn't exist
        return [
            {
                "name": "get_pizza_menu",
                "description": "Get pizza menu with available pizzas and sizes",
                "input_schema": {
                    "type": "object",
                    "properties": {},
                    "required": []
                }
            },
            {
                "name": "place_pizza_order",
                "description": "Place a pizza order",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "pizza": {
                            "type": "string",
                            "description": "Pizza type (e.g., Margherita, Pepperoni)"
                        },
                        "size": {
                            "type": "string",
                            "description": "Pizza size (small, medium, large)",
                            "enum": ["small", "medium", "large"]
                        }
                    },
                    "required": ["pizza", "size"]
                }
            },
            {
                "name": "track_order",
                "description": "Track order status by order ID",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": "Order ID to track"
                        }
                    },
                    "required": ["order_id"]
                }
            }
        ]


# ============================================
# MCP Protocol Endpoints
# ============================================

@app.get("/mcp/tools")
def list_mcp_tools():
    """
    MCP endpoint: List all available tools
    Returns tool definitions with schemas
    """
    tools = load_tools_schema()
    return JSONResponse(content={"tools": tools})


@app.post("/mcp/call")
def call_mcp_tool(request: Dict[str, Any]):
    """
    MCP endpoint: Call a tool
    
    Expected format:
    {
        "tool": "tool_name",
        "arguments": {...}
    }
    """
    tool_name = request.get("tool")
    arguments = request.get("arguments", {})
    
    if not tool_name:
        raise HTTPException(status_code=400, detail="Missing 'tool' field")
    
    # Route to appropriate tool handler
    try:
        if tool_name == "get_pizza_menu":
            result = get_menu()
            return JSONResponse(content={
                "result": result,
                "tool": tool_name
            })
        
        elif tool_name in ["place_pizza_order", "place_a_pizza_order"]:
            # Convert to format expected by place_order
            order_payload = {
                "pizza": arguments.get("pizza"),
                "size": arguments.get("size")
            }
            result = place_order(order_payload)
            
            # Format response for agent consumption
            return JSONResponse(content={
                "result": {
                    "order_id": result["order_id"],
                    "message": result["message"],
                    "eta": f"{result['eta_minutes']} minutes"
                },
                "tool": tool_name
            })
        
        elif tool_name == "track_order":
            order_id = arguments.get("order_id")
            if not order_id:
                raise HTTPException(status_code=400, detail="Missing 'order_id' argument")
            
            result = track_order(order_id)
            return JSONResponse(content={
                "result": result,
                "tool": tool_name
            })
        
        else:
            raise HTTPException(status_code=404, detail=f"Tool '{tool_name}' not found")
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Tool execution error: {str(e)}")


# ============================================
# Legacy REST Endpoints (for backward compatibility)
# ============================================

@app.get("/tools/menu")
def menu():
    """Legacy endpoint: Get menu"""
    return get_menu()


@app.post("/tools/order")
def order(payload: dict):
    """Legacy endpoint: Place order"""
    return place_order(payload)


@app.get("/tools/tracking/{order_id}")
def tracking(order_id: str):
    """Legacy endpoint: Track order"""
    return track_order(order_id)


# ============================================
# Health Check
# ============================================

@app.get("/health")
def health():
    """Health check endpoint"""
    return {"status": "healthy", "server": "pizza-mcp-server"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=3333)
