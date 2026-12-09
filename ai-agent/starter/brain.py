"""The 'brain': sends messages to an AI model running in Ollama.

By default that's the model on THIS laptop. Set OLLAMA_HOST in ai-agent/.env to use
another laptop's Ollama instead, e.g. OLLAMA_HOST=http://192.168.1.20:11434
"""
import os

import requests
from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())  # settings live in the .env file, not in the code
HOST = os.environ.get("OLLAMA_HOST", "http://localhost:11434")
URL = f"{HOST}/api/chat"
MODEL = "qwen2.5:3b"
WHERE = "this laptop" if "localhost" in HOST else HOST


def think(messages: list[dict], tools: list[dict] | None = None) -> dict:
    body = {"model": MODEL, "messages": messages, "stream": False}
    if tools:
        body["tools"] = tools
    resp = requests.post(URL, json=body, timeout=300)
    resp.raise_for_status()
    return resp.json()["message"]
