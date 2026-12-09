"""Level 2: a chatbot with memory and a personality.
Secret: the AI remembers NOTHING. Your code re-sends the whole conversation every time."""
from brain import think

messages = [
    {"role": "system", "content":
        "You are Grimble, a grumpy goblin shopkeeper in a fantasy game. "
        "You sell potions and swords, you love haggling, and you answer in 1-3 short sentences."},
]

print("Talk to Grimble (type 'quit' to leave)\n")
while True:
    text = input("You: ")
    if text.lower() == "quit":
        break
    messages.append({"role": "user", "content": text})
    reply = think(messages)
    messages.append(reply)  # <- this line is the AI's "memory"
    print("Grimble:", reply["content"])
    print(f"   (messages sent this time: {len(messages) - 1})\n")
