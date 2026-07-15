from datetime import datetime


def get_current_time() -> str:
    """Return the current local date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


DEFINITION = {
    "name": "get_current_time",
    "description": "Get the current local date and time.",
    "input_schema": {"type": "object", "properties": {}, "required": []},
}