"""Level 1: talk to an AI with nothing but an HTTP request."""
import json
import os
import time

import requests
from dotenv import find_dotenv, load_dotenv

question = "In one sentence, what are you?"   # TODO 1: ask your own question
# TODO 2: look at the "SENT TO" line. Which computer is the AI actually running on?
# TODO 3: find "eval_count" in the raw JSON. What is a token?

# Where is the AI? On this laptop, unless .env says another laptop (OLLAMA_HOST)
load_dotenv(find_dotenv())
url = os.environ.get("OLLAMA_HOST", "http://localhost:11434") + "/api/chat"

start = time.time()
resp = requests.post(
    url,
    json={
        "model": "qwen2.5:3b",
        "messages": [{"role": "user", "content": question}],
        "stream": False,
    },
)
resp.raise_for_status()
data = resp.json()
seconds = time.time() - start

print(f"SENT TO: {url}\n")
print("RAW JSON FROM THE AI:")
print(json.dumps(data, indent=2)[:600])
print("\nJUST THE ANSWER:", data["message"]["content"])
tokens = data["eval_count"]
print(f"\nTook {seconds:.1f}s, generated {tokens} tokens ({tokens / seconds:.1f} tokens/second)")
