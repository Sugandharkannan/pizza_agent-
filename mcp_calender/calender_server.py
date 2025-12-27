from mcp.server.fastmcp import FastMCP
from datetime import datetime
import uuid

mcp = FastMCP("Calendar MCP Server")

calendar_events = []

@mcp.tool()
def create_calendar_event(
    title: str,
    start_time: str,
    duration_minutes: int
):
    event_id = str(uuid.uuid4())

    event = {
        "event_id": event_id,
        "title": title,
        "start_time": start_time,
        "duration_minutes": duration_minutes
    }

    calendar_events.append(event)

    return {
        "status": "scheduled",
        "event_id": event_id,
        "message": "Calendar event created successfully"
    }

if __name__ == "__main__":
    mcp.run(port=4444)
