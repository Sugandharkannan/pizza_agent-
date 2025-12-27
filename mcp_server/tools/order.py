import json
import os
import uuid
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "../data/mock_db.json")

def place_order(order_payload: dict):
    """
    Places a pizza order and stores it in mock DB
    """

    with open(DB_PATH, "r") as f:
        db = json.load(f)

    order_id = str(uuid.uuid4())[:8]

    # Handle both old format (items) and new format (pizza, size)
    if "items" in order_payload:
        items = order_payload.get("items")
    else:
        # New format: pizza and size
        items = [{
            "pizza": order_payload.get("pizza", "Margherita"),
            "size": order_payload.get("size", "medium")
        }]
    
    order = {
        "order_id": order_id,
        "pizza": order_payload.get("pizza", items[0].get("pizza", "Margherita") if items else "Margherita"),
        "size": order_payload.get("size", items[0].get("size", "medium") if items else "medium"),
        "items": items,
        "status": "confirmed",
        "eta": "25 minutes",
        "eta_minutes": 25,
        "created_at": datetime.utcnow().isoformat()
    }

    # Store orders as dict for easy lookup by order_id
    if "orders" not in db:
        db["orders"] = {}
    elif isinstance(db["orders"], list):
        # Convert list to dict if needed
        db["orders"] = {o["order_id"]: o for o in db["orders"]}
    
    db["orders"][order_id] = order

    with open(DB_PATH, "w") as f:
        json.dump(db, f, indent=2)

    return {
        "message": "Order placed successfully",
        "order_id": order_id,
        "eta_minutes": 25
    }
