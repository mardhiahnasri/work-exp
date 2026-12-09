"""Level 1: talk to an AI with nothing but an HTTP request."""
import json
import os
import time

import requests
from dotenv import find_dotenv, load_dotenv

question = "In one sentence, what are you?"

load_dotenv(find_dotenv())  # reads OPENAI_API_KEY from the .env file (never put keys in code!)
url = "https://api.openai.com/v1/chat/completions"

start = time.time()
resp = requests.post(
    url,
    headers={"Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}"},
    json={
        "model": os.environ.get("OPENAI_MODEL", "gpt-4.1-mini"),
        "messages": [{"role": "user", "content": question}],
    },
)
resp.raise_for_status()
data = resp.json()
seconds = time.time() - start

print(f"SENT TO: {url}\n")
print("RAW JSON FROM THE AI:")
print(json.dumps(data, indent=2)[:900])
print("\nJUST THE ANSWER:", data["choices"][0]["message"]["content"])
tokens = data["usage"]["completion_tokens"]
print(f"\nTook {seconds:.1f}s, generated {tokens} tokens ({tokens / seconds:.1f} tokens/second)")
