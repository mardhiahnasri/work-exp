# Build Your Own AI Agent. Runs on Ali's copy by default; finished version: make level3 DIR=solution
DIR   ?= starter
# Use ai-agent/.venv if it exists (Ali's laptop), otherwise ../.venv (this laptop)
PY    := $(abspath $(firstword $(wildcard .venv/bin/python) ../.venv/bin/python))

.PHONY: help setup check level1 level2 level3 level4 hack finance test forget-key

help:      ## Show all commands
	@grep -E '^[a-z0-9-]+:.*##' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-10s %s\n", $$1, $$2}'

setup:     ## One-off: install packages and save the OpenAI key in .env
	python3 -m venv .venv
	.venv/bin/pip install -q openai-agents requests python-dotenv pytest
	@if grep -qs '^OPENAI_API_KEY=.' .env; then echo ".env already has a key, leaving it alone."; \
	else read -s -p "Paste the OpenAI API key (it won't show), then press Enter: " k; echo; \
	     echo "OPENAI_API_KEY=$$k" >> .env; chmod 600 .env; echo "Saved to .env"; fi
	@$(MAKE) --no-print-directory check

check:     ## Check the AI answers
	@cd solution && $(PY) -c "import brain; r = brain.think([{'role': 'user', 'content': 'Say OK'}]); print(f'Using {brain.MODEL} on OpenAI: {r[\"content\"].strip()[:40]}')"

level1:    ## Talk to the AI with one HTTP request
	cd $(DIR) && $(PY) level1_hello.py

level2:    ## Chatbot with memory + personality
	cd $(DIR) && $(PY) level2_chat.py

level3:    ## Agent: AI + tools + a loop
	cd $(DIR) && $(PY) level3_agent.py

level4:    ## AI Dungeon Master, built with the Agents SDK
	cd $(DIR) && $(PY) level4_dungeon.py

finance:   ## 💰 Hackathon track: Finny the finance advisor
	cd $(DIR) && $(PY) finance_agent.py

hack:      ## 🏆 Hackathon: run your own agent (my_agent.py)
	cd starter && $(PY) my_agent.py

test:      ## 🧪 Run the tests for your agent's tools
	cd $(DIR) && $(PY) -m pytest -v

forget-key: ## After the session: delete the API key from this laptop
	rm -f .env && echo "Key removed."
