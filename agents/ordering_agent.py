import sys
import os
# Add parent directory to path to import mcp_client
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from mcp_server.mcp_client import MCPClient
from agents.a2a_protocol import send_a2a_message

class PizzaOrderingAgent:
    """
    AI Ordering Agent that:
    - Understands user intent
    - Calls Pizza MCP server
    - Manages order state
    """

    def __init__(self, mcp_server_url="http://localhost:3333"):
        self.client = MCPClient(mcp_server_url)
        self.order_context = {}

    # -----------------------------
    # 1. Natural Language Parsing
    # -----------------------------
    def extract_order_details(self, user_input: str):
        text = user_input.lower()

        # Pizza type extraction
        if "margherita" in text:
            pizza = "Margherita"
        elif "pepperoni" in text:
            pizza = "Pepperoni"
        else:
            pizza = "Margherita"  # default fallback

        # Size extraction
        if "large" in text:
            size = "large"
        elif "medium" in text:
            size = "medium"
        elif "small" in text:
            size = "small"
        else:
            size = "medium"  # default fallback

        return pizza, size

    # -----------------------------
    # 2. Place Order via MCP
    # -----------------------------
    def place_order(self, pizza: str, size: str):
        response = self.client.call_tool(
            "place_pizza_order",
            {
                "pizza": pizza,
                "size": size
            }
        )

        # Save state for later (Phase 3)
        self.order_context = {
            "order_id": response["order_id"],
            "pizza": pizza,
            "size": size,
            "eta": response["eta"]
        }

        return self.order_context

    # -----------------------------
    # 3. Handle User Request
    # -----------------------------
    def handle_user_message(self, user_input: str):
        pizza, size = self.extract_order_details(user_input)
        order_info = self.place_order(pizza, size)

        return (
            f"✅ Order Confirmed!\n"
            f"🍕 Pizza: {order_info['pizza']}\n"
            f"📏 Size: {order_info['size']}\n"
            f"🆔 Order ID: {order_info['order_id']}\n"
            f"⏱ ETA: {order_info['eta']}"
        )

    # -----------------------------
    # 4. Export for Phase 3 Agent (A2A)
    # -----------------------------
    def export_order_context(self):
        """
        Used by Scheduling Agent (A2A)
        Returns raw context dict
        """
        return self.order_context
    
    def send_to_scheduling_agent(self, scheduling_agent_id: str = "scheduling_agent"):
        """
        Send order context to scheduling agent via A2A protocol
        
        Args:
            scheduling_agent_id: ID of the scheduling agent
            
        Returns:
            A2A message dict
        """
        if not self.order_context:
            raise ValueError("No order context available. Place an order first.")
        
        return send_a2a_message(
            sender="ordering_agent",
            receiver=scheduling_agent_id,
            payload=self.order_context
        )


# -----------------------------
# CLI DEMO
# -----------------------------
if __name__ == "__main__":
    agent = PizzaOrderingAgent()

    print("🍕 Pizza Ordering Agent Ready!")
    print("Type your order (or 'exit'):\n")

    while True:
        user_input = input("User: ")
        if user_input.lower() == "exit":
            break

        response = agent.handle_user_message(user_input)
        print("\nAgent:")
        print(response)
        print("-" * 40)
