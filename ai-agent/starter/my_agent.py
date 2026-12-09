"""🏆 HACKATHON: build your own AI agent.
Run it with:  make hack

You have everything you unlocked today:
  🧠 brain   -> think()            (Power-up 1)
  📜 memory  -> the messages list  (Power-up 2)
  🔧 tools   -> Python functions   (Power-up 3)
Only change the parts marked ✏️. The agent loop at the bottom already works.
"""
import json
import random

from brain import think

# ✏️ 1. WHO IS YOUR AGENT?  Name, personality, job, rules.
NAME = "Agent"
PERSONALITY = (
    "You are a friendly assistant. Keep answers short. "
    "Always use your tools when they can help, and never make up their results."
)


# ✏️ 2. WHAT CAN IT DO?  Write normal Python functions. Python does the real work.
def flip_coin() -> str:
    return random.choice(["heads", "tails"])


# ✏️ 3. THE MENU: the AI chooses tools ONLY from these descriptions, so write them well.
def tool(func, description, params=None, required=None):
    return func, {"type": "function", "function": {
        "name": func.__name__, "description": description,
        "parameters": {"type": "object", "properties": params or {}, "required": required or []}}}


TOOLS = dict([
    ("flip_coin", tool(flip_coin, "Flip a coin. Returns heads or tails.")),
    # ("my_tool", tool(my_tool, "What it does", {"arg": {"type": "string"}}, ["arg"])),
])


# ─── The agent loop (you wrote this in Power-up 3, no need to change it) ───
def run_tools(calls):
    for call in calls:
        name, args = call["function"]["name"], call["function"]["arguments"]
        try:
            result = TOOLS[name][0](**args)
        except Exception as e:
            result = f"ERROR: {e}"
        print(f"   🔧 {name}({args}) -> {result}")
        messages.append({"role": "tool", "tool_name": name, "content": json.dumps(result)})


def main():
    messages.append({"role": "system", "content": PERSONALITY})
    menu = [schema for _, schema in TOOLS.values()]
    print(f"🤖 {NAME} is online ({len(TOOLS)} tools). Type 'quit' to leave.\n")
    while (text := input("You: ")).lower() != "quit":
        messages.append({"role": "user", "content": text})
        while True:
            reply = think(messages, tools=menu)
            messages.append(reply)
            if not reply.get("tool_calls"):
                break
            run_tools(reply["tool_calls"])
        print(f"{NAME}:", reply["content"], "\n")


messages: list[dict] = []

if __name__ == "__main__":
    main()
