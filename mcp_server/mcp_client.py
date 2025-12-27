"""
MCP Client for communicating with MCP servers
Implements HTTP-based MCP protocol for tool calling
"""
import requests
from typing import Dict, Any, Optional


class MCPClient:
    """
    HTTP-based MCP client for calling MCP server tools
    """
    
    def __init__(self, server_url: str):
        """
        Initialize MCP client
        
        Args:
            server_url: Base URL of the MCP server (e.g., "http://localhost:3333")
        """
        self.server_url = server_url.rstrip('/')
        self.tools_url = f"{self.server_url}/mcp/tools"
        self.call_url = f"{self.server_url}/mcp/call"
    
    def list_tools(self) -> list:
        """
        List available tools from MCP server
        
        Returns:
            List of tool definitions
        """
        try:
            response = requests.get(self.tools_url, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise ConnectionError(f"Failed to connect to MCP server: {e}")
    
    def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """
        Call an MCP tool
        
        Args:
            tool_name: Name of the tool to call
            arguments: Tool arguments
            
        Returns:
            Tool response
        """
        payload = {
            "tool": tool_name,
            "arguments": arguments
        }
        
        try:
            response = requests.post(self.call_url, json=payload, timeout=10)
            response.raise_for_status()
            result = response.json()
            
            # Handle MCP response format
            if "result" in result:
                return result["result"]
            elif "output" in result:
                return result["output"]
            else:
                return result
                
        except requests.exceptions.RequestException as e:
            raise ConnectionError(f"Failed to call MCP tool '{tool_name}': {e}")
    
    def get_tool_schema(self, tool_name: str) -> Optional[Dict]:
        """
        Get schema for a specific tool
        
        Args:
            tool_name: Name of the tool
            
        Returns:
            Tool schema or None if not found
        """
        tools = self.list_tools()
        for tool in tools:
            if tool.get("name") == tool_name:
                return tool
        return None

