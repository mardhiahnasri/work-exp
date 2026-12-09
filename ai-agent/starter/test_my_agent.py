"""🧪 Tests: run with  make test
The AI gives different answers every time, so we can't test it exactly.
But YOUR tools are normal Python, so we can test them properly."""
from my_agent import agent, flip_coin


def test_flip_coin_gives_heads_or_tails():
    for _ in range(100):
        assert flip_coin() in ("heads", "tails")


def test_every_tool_has_a_description():
    # The AI picks tools ONLY from their docstrings, so a missing one is a bug.
    for tool in agent.tools:
        assert len(tool.description) > 10, f"{tool.name} needs a docstring"


# ✏️ TODO: write a test for YOUR tool. What should it return? What input could break it?
