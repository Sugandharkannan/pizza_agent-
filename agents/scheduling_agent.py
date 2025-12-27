import sys
import os
# Add parent directory to path to import mcp_client
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from mcp_server.mcp_client import MCPClient
from agents.a2a_protocol import receive_a2a_message, A2AMessage
from datetime import datetime, timedelta

class SchedulingAgent:
    """
    Scheduling Agent that:
    - Receives order details via A2A
    - Coordinates delivery
    - Uses Calendar MCP server
    """

    def __init__(self, calendar_mcp_url="http://localhost:4444"):
        self.calendar_client = MCPClient(calendar_mcp_url)

    # -----------------------------
    # 1. Schedule Pizza Delivery
    # -----------------------------
    def schedule_delivery(self, order_context: dict):
        """
        Schedule delivery using calendar MCP server
        
        Args:
            order_context: Dict with order_id, eta, pizza, size
            
        Returns:
            Dict with order_id, delivery_time, calendar_event_id
        """
        # Parse ETA - handle both "25 minutes" string and int formats
        eta = order_context.get("eta", "25 minutes")
        if isinstance(eta, str):
            try:
                eta_minutes = int(eta.split()[0])
            except (ValueError, IndexError):
                eta_minutes = 25  # default fallback
        else:
            eta_minutes = int(eta)

        delivery_time = datetime.now() + timedelta(minutes=eta_minutes)
        delivery_time_str = delivery_time.strftime("%Y-%m-%d %H:%M:%S")

        title = f"Pizza Delivery - Order {order_context['order_id']}"

        try:
            response = self.calendar_client.call_tool(
                "create_calendar_event",
                {
                    "title": title,
                    "start_time": delivery_time_str,
                    "duration_minutes": 30
                }
            )
            
            # Handle different response formats
            if isinstance(response, dict):
                event_id = response.get("event_id") or response.get("calendar_event_id")
            else:
                event_id = str(response)
            
            return {
                "order_id": order_context["order_id"],
                "delivery_time": delivery_time_str,
                "calendar_event_id": event_id
            }
        except Exception as e:
            # Fallback if calendar server unavailable
            return {
                "order_id": order_context["order_id"],
                "delivery_time": delivery_time_str,
                "calendar_event_id": None,
                "error": f"Calendar scheduling failed: {str(e)}"
            }

    # -----------------------------
    # 2. A2A Entry Point
    # -----------------------------
    def handle_order_from_agent(self, order_context: dict):
        """
        Handle order from another agent (can accept dict or A2A message)
        """
        # If it's an A2A message, extract payload
        if isinstance(order_context, dict) and "payload" in order_context:
            order_context = receive_a2a_message(order_context)
        
        confirmation = self.schedule_delivery(order_context)

        return (
            f"Delivery Scheduled!\n"
            f"Order ID: {confirmation['order_id']}\n"
            f"Delivery Time: {confirmation['delivery_time']}\n"
            f"Calendar Event ID: {confirmation['calendar_event_id']}"
        )
    
    def handle_a2a_message(self, a2a_message: dict):
        """
        Handle incoming A2A message
        
        Args:
            a2a_message: A2A message dict with sender, receiver, payload, timestamp
            
        Returns:
            Response message
        """
        # Validate and extract payload
        order_context = receive_a2a_message(a2a_message)
        
        # Process the order
        return self.handle_order_from_agent(order_context)


# -----------------------------
# CLI DEMO (A2A Simulation)
# -----------------------------
if __name__ == "__main__":
    scheduling_agent = SchedulingAgent()

    # Simulated message from Ordering Agent
    sample_order_context = {
        "order_id": "abc-123",
        "pizza": "Margherita",
        "size": "large",
        "eta": "20 minutes"
    }

    print("📨 Received order from Ordering Agent\n")
    response = scheduling_agent.handle_order_from_agent(sample_order_context)

    print("Scheduling Agent Response:")
    print(response)
