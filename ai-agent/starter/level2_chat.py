"""Level 2: a chatbot with memory and a personality."""
from brain import think

print("Chat with the AI (type 'quit' to leave)\n")
while True:
    text = input("You: ")
    if text.lower() == "quit":
        break

    # BUG: try saying "my name is Ali", then ask "what's my name?"
    messages = [{"role": "user", "content": text}]
    # TODO 1: fix the memory. Hint: the AI remembers NOTHING by itself.
    #         Your code has to keep a list of the whole conversation and send ALL of it.
    # TODO 2: give the AI a personality by putting this at the START of the list:
    #         {"role": "system", "content": "You are Grimble, a grumpy goblin shopkeeper..."}

    reply = think(messages)
    print("AI:", reply["content"], "\n")
