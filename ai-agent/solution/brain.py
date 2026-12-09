"""The 'brain': sends messages to an OpenAI model in the cloud.

The API key lives in ai-agent/.env (OPENAI_API_KEY=...), never in the code.
`make setup` writes that file for you.
"""
import os

import requests
from agents import set_tracing_disabled
from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())  # settings live in the .env file, not in the code
set_tracing_disabled(True)  # the Agents SDK would otherwise upload a log of every run to OpenAI
URL = "https://api.openai.com/v1/chat/completions"
MODEL = os.environ.get("OPENAI_MODEL", "gpt-4.1-mini")


def think(messages: list[dict], tools: list[dict] | None = None) -> dict:
    """Power-ups 1-3: send the whole chat to the AI with one HTTP request, get its reply back."""
    body = {"model": MODEL, "messages": messages}
    if tools:
        body["tools"] = tools
    headers = {"Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}"}
    resp = requests.post(URL, json=body, headers=headers, timeout=60)
    resp.raise_for_status()
    msg = resp.json()["choices"][0]["message"]
    reply = {"role": "assistant", "content": msg.get("content") or ""}
    if msg.get("tool_calls"):
        reply["tool_calls"] = msg["tool_calls"]
    return reply


def show_tool_calls(result, icon="🔧"):
    """Agents SDK: print the tools the AI used during one run, so you can see the loop working."""
    for item in result.new_items:
        if item.type == "tool_call_item":
            print(f"   {icon} {item.raw_item.name}({item.raw_item.arguments})", end="")
        elif item.type == "tool_call_output_item":
            print(f" -> {item.output}")
