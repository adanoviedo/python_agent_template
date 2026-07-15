# python_agent_template

Starter template for AI agents built directly on the Anthropic API.
Pattern: a generic agent loop (`agent.py`) + a tool registry (`tools/`)
+ validated settings (`config.py`). Per project, only tools and the
system prompt change.

## New project checklist

1. Create a new repo from this template (GitHub: "Use this template")
2. Rename: `name` in `pyproject.toml`
3. (Optional) Rename `src/my_agent/` — update imports in `agent.py`,
   `tools/__init__.py`, and `tests/` to match
4. `python -m venv .venv` and activate
5. `pip install -e ".[dev]"`
6. Copy `.env.example` to `.env`, fill in real values
7. `pytest` — all green before writing any code
8. Replace `tools/example.py` with real tools; update `SYSTEM_PROMPT`

## Adding a tool

1. New file in `src/my_agent/tools/` exporting the function + `DEFINITION`
2. Register both in `tools/__init__.py` (`TOOL_DEFINITIONS`, `TOOL_HANDLERS`)
3. Add a test in `tests/`

## Run

```
python -m my_agent.agent
```