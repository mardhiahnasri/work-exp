"""Final level: an AI Dungeon Master, built with the OpenAI Agents SDK.
The SDK runs the agent loop you wrote in Power-up 3 for you. Real teams use SDKs like this.
The AI tells the story, YOUR code owns the rules: dice rolls and the inventory are real Python."""
from agents import Agent, Runner, function_tool

from brain import MODEL, show_tool_calls
from tools import INVENTORY, add_item, show_inventory, skill_check

# TODO 1: change the story! Space pirates? Zombie school? Edit the instructions below.
# TODO 2: add your own rule, e.g. "the player has 3 lives". Can you make Python track it with a new tool?
dm = Agent(
    name="Dungeon Master",
    model=MODEL,
    instructions=(
        "You are the Dungeon Master of a short, funny fantasy adventure. Describe scenes in 2-4 sentences "
        "and end each turn by asking what the player does. Whenever the player tries something risky, call "
        "skill_check and describe a SUCCESS or FAIL exactly as it says. When the player picks something up, "
        "call add_item. Never invent results."),
    # function_tool turns a normal Python function into a tool. Its docstring becomes the description.
    tools=[function_tool(skill_check), function_tool(add_item), function_tool(show_inventory)],
)

print("⚔️  AI DUNGEON  (type 'quit' to leave, 'inv' to check your bag)\n")
history = []                      # the memory, same idea as Power-up 2
text = "Start the adventure."
while text.lower() != "quit":
    if text.lower() == "inv":
        print("   🎒", INVENTORY or "empty", "\n")
    else:
        result = Runner.run_sync(dm, history + [{"role": "user", "content": text}])
        show_tool_calls(result, "🎲")
        history = result.to_input_list()      # the whole chat so far, ready for next time
        print("\nDM:", result.final_output, "\n")
    text = input("You: ")
