"""Final level: an AI Dungeon Master. The AI tells the story,
YOUR code owns the rules: dice rolls and the inventory are real Python, not AI guesses."""
import json

from brain import think
from tools import INVENTORY, TOOLS

menu = [TOOLS[name][1] for name in ["skill_check", "add_item", "show_inventory"]]
# TODO 1: change the story! Space pirates? Zombie school? Edit the system prompt below.
# TODO 2: add your own rule, e.g. "the player has 3 lives" - can you make Python track it with a tool?
messages = [{"role": "system", "content":
             "You are the Dungeon Master of a short, funny fantasy adventure. Describe scenes in 2-4 sentences "
             "and end each turn by asking what the player does. Whenever the player tries something risky, call "
             "skill_check and describe a SUCCESS or FAIL exactly as it says. When the player picks something up, "
             "call add_item. Never invent results."}]

print("⚔️  AI DUNGEON  (type 'quit' to leave, 'inv' to check your bag)\n")
messages.append({"role": "user", "content": "Start the adventure."})
while True:
    while True:
        reply = think(messages, tools=menu)
        messages.append(reply)
        calls = reply.get("tool_calls") or []
        if not calls:
            break
        for call in calls:
            name, args = call["function"]["name"], call["function"]["arguments"]
            try:
                result = TOOLS[name][0](**args)
            except Exception as e:
                result = f"ERROR: {e}"
            print(f"   🎲 {name}({args}) -> {result}")
            messages.append({"role": "tool", "tool_name": name, "content": json.dumps(result)})
    print("\nDM:", reply["content"], "\n")

    text = input("You: ")
    if text.lower() == "quit":
        break
    if text.lower() == "inv":
        print("   🎒", INVENTORY or "empty")
        text = input("You: ")
    messages.append({"role": "user", "content": text})
