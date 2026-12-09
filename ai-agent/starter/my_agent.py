"""🏆 HACKATHON: build your own AI agent with the OpenAI Agents SDK.
Run it with:  make hack

You have everything you unlocked today:
  🧠 brain   -> the AI model             (Power-up 1)
  📜 memory  -> the history list         (Power-up 2)
  🔧 tools   -> Python functions         (Power-up 3)
The SDK runs the agent loop from Power-up 3 for you. Only change the parts marked ✏️.
"""
import random

from agents import Agent, Runner, function_tool

from brain import MODEL, show_tool_calls

# ✏️ 1. WHO IS YOUR AGENT?  Name, personality, job, rules.
NAME = "Agent"
PERSONALITY = (
    "You are a friendly assistant. Keep answers short. "
    "Always use your tools when they can help, and never make up their results."
)


# ✏️ 2. WHAT CAN IT DO?  Write normal Python functions. Python does the real work.
#       The docstring (the text in """ quotes) is what the AI reads to decide when to use it.
def flip_coin() -> str:
    """Flip a coin. Returns heads or tails."""
    return random.choice(["heads", "tails"])


# ✏️ 3. THE MENU: add each tool here. The AI can only use tools on this list.
agent = Agent(
    name=NAME,
    model=MODEL,
    instructions=PERSONALITY,
    tools=[
        function_tool(flip_coin),
        # function_tool(my_tool),
    ],
)


# ─── Chat loop with memory (no need to change it) ───
def main():
    print(f"🤖 {NAME} is online ({len(agent.tools)} tools). Type 'quit' to leave.\n")
    history = []
    while (text := input("You: ")).lower() != "quit":
        result = Runner.run_sync(agent, history + [{"role": "user", "content": text}])
        show_tool_calls(result)
        history = result.to_input_list()
        print(f"{NAME}:", result.final_output, "\n")


if __name__ == "__main__":
    main()
