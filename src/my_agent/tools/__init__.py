from my_agent.tools import example

# Schemas sent to the API so Claude knows what tools exist
TOOL_DEFINITIONS = [
    example.DEFINITION,
]

# Name -> callable, used to execute what Claude requests
TOOL_HANDLERS = {
    "get_current_time": example.get_current_time,
}