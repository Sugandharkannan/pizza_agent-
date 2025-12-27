import json
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "../data/mock_db.json")

def get_menu():
    with open(DB_PATH, "r") as f:
        db = json.load(f)

    return {
        "menu": db["menu"]
    }
