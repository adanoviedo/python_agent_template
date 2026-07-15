from anthropic import Anthropic

from my_agent.config import settings
from my_agent.tools import TOOL_DEFINITIONS, TOOL_HANDLERS

client = Anthropic(api_key=settings.anthropic_api_key)

SYSTEM_PROMPT = "You are a helpful assistant."  # customize per agent


def run_agent(user_message: str) -> str:
    messages = [{"role": "user", "content": user_message}]

    for _ in range(settings.max_loop_iterations):
        response = client.messages.create(
            model=settings.model,
            max_tokens=settings.max_tokens,
            system=SYSTEM_PROMPT,
            tools=TOOL_DEFINITIONS,
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason != "tool_use":
            return "".join(b.text for b in response.content if b.type == "text")

        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                handler = TOOL_HANDLERS[block.name]
                result = handler(**block.input)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": str(result),
                })
        messages.append({"role": "user", "content": tool_results})

    return "Stopped: hit max_loop_iterations before a final answer."


if __name__ == "__main__":
    print(run_agent("What time is it right now?"))