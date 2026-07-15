from my_agent.tools import TOOL_DEFINITIONS, TOOL_HANDLERS


def test_every_definition_has_a_handler():
    defined = {t["name"] for t in TOOL_DEFINITIONS}
    handled = set(TOOL_HANDLERS)
    assert defined == handled


def test_get_current_time_returns_string():
    result = TOOL_HANDLERS["get_current_time"]()
    assert isinstance(result, str)
    assert len(result) > 0