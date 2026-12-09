"""Level 3: turn the chatbot into an AGENT.
An agent = an AI + tools + a loop. This loop is (a tiny version of) what Cursor runs."""
import json

from brain import think
from tools import TOOLS

ACTIVE = ["calculate", "roll_dice"]
menu = [TOOLS[name][1] for name in ACTIVE]

messages = [{"role": "system", "content":
             "You are a helpful assistant. Always use your tools for maths and randomness."}]

print("Agent ready. Try: 'what is 48291 * 7317?' ('quit' to leave)\n")
while True:
    text = input("You: ")
    if text.lower() == "quit":
        break
    messages.append({"role": "user", "content": text})

    while True:
        reply = think(messages, tools=menu)
        messages.append(reply)
        calls = reply.get("tool_calls") or []
        if not calls:
            break
        for call in calls:
            name = call["function"]["name"]        # e.g. "calculate"
            args = json.loads(call["function"]["arguments"])   # e.g. {"expression": "48291 * 7317"}
            print(f"   🔧 The AI wants to run {name}({args})")

            # TODO: the AI can't run code. YOU have to.
            #   1. find the Python function:   func = TOOLS[name][0]
            #   2. run it with the arguments:  result = func(**args)
            result = "not implemented yet"

            print(f"   -> {result}")
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": json.dumps(result)})

    print("AI:", reply["content"], "\n")

# EXPERIMENT: remove "calculate" from ACTIVE and ask the same sum. Is the AI right without a tool?
