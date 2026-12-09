# Build Your Own AI Agent. Runs on Ali's copy by default; finished version: make level3 DIR=solution
DIR   ?= starter
MODEL := qwen2.5:3b
# Use ai-agent/.venv if it exists (Ali's laptop), otherwise ../.venv (this laptop)
PY    := $(abspath $(firstword $(wildcard .venv/bin/python) ../.venv/bin/python))

.PHONY: help setup client check level1 level2 level3 level4 hack finance test

help:      ## Show all commands
	@grep -E '^[a-z0-9]+:.*##' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-8s %s\n", $$1, $$2}'

setup:     ## Download the AI model (~2 GB, do this the day before)
	ollama pull $(MODEL)
	../.venv/bin/pip install -q requests python-dotenv

client:    ## On Ali's laptop (WSL): make client SERVER=<your IP>
	python3 -m venv .venv
	.venv/bin/pip install -q requests python-dotenv pytest
	@if [ -f .env ]; then echo ".env already exists, leaving it alone."; \
	elif [ -z "$(SERVER)" ]; then echo "Add your IP: make client SERVER=192.168.x.x"; exit 1; \
	else echo "OLLAMA_HOST=http://$(SERVER):11434" > .env; echo "Wrote .env -> http://$(SERVER):11434"; fi
	@$(MAKE) --no-print-directory check

check:     ## Check the AI is reachable
	@cd solution && $(PY) -c "import brain; r = brain.think([{'role': 'user', 'content': 'Say OK'}]); print(f'Using {brain.MODEL} on {brain.WHERE}: {r[\"content\"].strip()[:40]}')"

level1:    ## Talk to the AI with one HTTP request
	cd $(DIR) && $(PY) level1_hello.py

level2:    ## Chatbot with memory + personality
	cd $(DIR) && $(PY) level2_chat.py

level3:    ## Agent: AI + tools + a loop
	cd $(DIR) && $(PY) level3_agent.py

level4:    ## Final level: AI Dungeon Master game
	cd $(DIR) && $(PY) level4_dungeon.py

finance:   ## 💰 Hackathon track: Finny the finance advisor
	cd $(DIR) && $(PY) finance_agent.py

hack:      ## 🏆 Hackathon: run your own agent (my_agent.py)
	cd starter && $(PY) my_agent.py

test:      ## 🧪 Run the tests for your agent's tools
	cd $(DIR) && $(PY) -m pytest -v
