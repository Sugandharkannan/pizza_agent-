"""
A2A Protocol Definition
-----------------------
This module defines the standard Agent-to-Agent (A2A) message
format and helper functions for communication between agents.
"""

from datetime import datetime
from typing import Dict


class A2AMessage:
    """
    Standard A2A message structure
    """

    def __init__(
        self,
        sender: str,
        receiver: str,
        payload: Dict
    ):
        self.sender = sender
        self.receiver = receiver
        self.payload = payload
        self.timestamp = datetime.utcnow().isoformat()

    def to_dict(self) -> Dict:
        return {
            "sender": self.sender,
            "receiver": self.receiver,
            "timestamp": self.timestamp,
            "payload": self.payload
        }


# --------------------------------------------------
# Validation
# --------------------------------------------------

def validate_order_payload(payload: Dict) -> bool:
    """
    Validate order payload sent from Ordering Agent
    to Scheduling Agent
    """

    required_fields = [
        "order_id",
        "pizza",
        "size",
        "eta"
    ]

    for field in required_fields:
        if field not in payload:
            raise ValueError(f"Missing required field: {field}")

    return True


# --------------------------------------------------
# A2A Send / Receive Helpers
# --------------------------------------------------

def send_a2a_message(
    sender: str,
    receiver: str,
    payload: Dict
) -> Dict:
    """
    Create and validate an A2A message
    """

    validate_order_payload(payload)

    message = A2AMessage(
        sender=sender,
        receiver=receiver,
        payload=payload
    )

    return message.to_dict()


def receive_a2a_message(message: Dict) -> Dict:
    """
    Receive and extract payload from A2A message
    """

    if "payload" not in message:
        raise ValueError("Invalid A2A message: payload missing")

    return message["payload"]
