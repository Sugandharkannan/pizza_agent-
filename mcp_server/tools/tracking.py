import json
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "../data/mock_db.json")

def track_order(order_id: str):
    with open(DB_PATH, "r") as f:
        db = json.load(f)

    # Handle both list and dict formats for backward compatibility
    orders = db.get("orders", {})
    
    # If orders is a list, convert to dict lookup
    if isinstance(orders, list):
        order = next((o for o in orders if o.get("order_id") == order_id), None)
    else:
        # orders is already a dict
        order = orders.get(order_id)

    if not order:
        return {"error": f"Order {order_id} not found"}

    # Return standardized format
    return {
        "order_id": order.get("order_id", order_id),
        "pizza": order.get("pizza", "Unknown"),
        "size": order.get("size", "Unknown"),
        "status": order.get("status", "unknown"),
        "eta": order.get("eta", order.get("eta_minutes", "N/A"))
    }
