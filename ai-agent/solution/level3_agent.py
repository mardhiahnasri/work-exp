"""Level 3: turn the chatbot into an AGENT.
An agent = an AI + tools + a loop. This loop is (a tiny version of) what Cursor runs."""
import json

from brain import think
from tools import TOOLS

ACTIVE = ["calculate", "roll_dice"]      # try removing "calculate" and ask a hard sum!
menu = [TOOLS[name][1] for name in ACTIVE]

messages = [{"role": "system", "content":
             "You are a helpful assistant. Always use your tools for maths and randomness."}]

print("Agent ready. Try: 'what is 48291 * 7317?' or 'roll two six-sided dice' ('quit' to leave)\n")
while True:
    text = input("You: ")
    if text.lower() == "quit":
        break
    messages.append({"role": "user", "content": text})

    # THE AGENT LOOP: keep going until the AI stops asking for tools
    while True:
        reply = think(messages, tools=menu)
        messages.append(reply)
        calls = reply.get("tool_calls") or []
        if not calls:
            break
        for call in calls:
            name = call["function"]["name"]
            args = json.loads(call["function"]["arguments"])
            func = TOOLS[name][0]
            try:
                result = func(**args)
            except Exception as e:
                result = f"ERROR: {e}"
            print(f"   🔧 AI asked to run {name}({args}) -> {result}")
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": json.dumps(result)})

    print("AI:", reply["content"], "\n")
