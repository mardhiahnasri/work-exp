# AI Agent Mini Hackathon (90 min)

A mini sprint that follows a software engineer's real week: ticket → design → branch → build → test → review → demo.
The thing Ali builds is an AI agent that uses a small model (`qwen2.5:3b`) running in Ollama on your laptop.
Ali's laptop can use it over the Wi-Fi (see below), so his laptop doesn't need the model.
Present from `../overview.html`, which has one section per phase.

- `starter/`: Ali's copy. Levels 1–4 have gaps to fill in. `my_agent.py` is the hackathon template, and `test_my_agent.py` holds its tests.
- `solution/`: finished levels 1–4. `level4_dungeon.py` is a complete example agent.
- **💰 Fintech track (recommended, Ali likes fintech):** `finance_agent.py` is *Finny*, a finance coach for teens in RM.
  The starter version has one working tool (`compound_interest`); Ali writes `savings_plan` and `budget_split` and adds tests in
  `test_finance_agent.py`. Run with `make finance` (finished version: `make finance DIR=solution`).

## The day before

```bash
cd ~/Development/work-exp/ai-agent
make setup                      # local backup model (~2 GB), already done on this laptop
make check                      # should say: Using qwen2.5:3b on this laptop: OK
make level3 DIR=solution        # practice run
make hack && make test          # check the template works
rm -rf starter/.git             # so Ali starts Git from scratch
```

## If Ali uses a different laptop: your laptop is his AI server

His laptop doesn't need Ollama or the model. It sends its requests to your laptop over the office Wi-Fi.

**On your laptop** (allow other machines to connect; undo after the session):

```bash
sudo systemctl edit ollama        # add these 2 lines in the editor, then save:
#   [Service]
#   Environment="OLLAMA_HOST=0.0.0.0"
sudo systemctl restart ollama
hostname -I                       # your IP on the office Wi-Fi, e.g. 192.168.1.20
```

**On Ali's laptop** (Windows with Ubuntu in WSL). Everything below runs in the **Ubuntu (WSL) terminal**, not PowerShell.

1. On **your** laptop, share the zip (it's in `work-exp/share/`):
   ```bash
   cd ~/Development/work-exp/share && python3 -m http.server 8000     # Ctrl+C when he's downloaded it
   ```
2. On **his** laptop, in Ubuntu (WSL):
   ```bash
   sudo apt update && sudo apt install -y make python3-venv          # one-off, if missing
   cd ~ && curl -O http://<your IP>:8000/ai-agent.zip
   python3 -m zipfile -e ai-agent.zip . && cd ai-agent
   make client SERVER=<your IP>     # creates .venv, installs packages, writes .env, then tests
   ```
   It should end with `Using qwen2.5:3b on http://<your IP>:11434: OK`. After that, every `make` command works as on your laptop.
3. **Cursor:** keep the files inside WSL (`~/ai-agent`), not on `C:`. From the WSL terminal run `cursor .`,
   or in Cursor use *Connect to WSL*, so Cursor edits the same files that `make` runs.

**Test this at the office beforehand.** Some office networks block laptops from talking to each other.
If it's blocked, the fallback is Ali coding on your laptop.

**After the session**, turn sharing off: `sudo systemctl revert ollama && sudo systemctl restart ollama`.
While it's on, anyone on the same Wi-Fi can use your Ollama.

Something worth pointing out to Ali: this is exactly frontend/backend. His laptop is the client, yours is the server,
and they talk over the network with HTTP and JSON.

## Run sheet

| Time | Phase | Ali does | Command |
|---|---|---|---|
| 0–15 | 👩‍💻 The job | You explain what software engineers do and walk through a normal week | (page section 0) |
| 15–20 | 🎫 Ticket | Reads HACK-1, picks a track | |
| 20–25 | 📐 Design | Clicks through the agent diagram, sketches his own agent on paper | |
| 25–30 | 🌿 Branch | `git init`, first commit, `git switch -c HACK-1-my-agent` | in `starter/` |
| 30–40 | ⚡ Power-ups | Runs level 1 (reads the raw JSON), fixes level 2's memory, fills in level 3's 2 lines | `make level1/2/3` |
| 40–65 | 🛠️ Hack | Personality + 2 tools in `my_agent.py`. Commits whenever something works | `make hack` |
| 65–72 | 🧪 Test | Writes a test for each of his tools | `make test` |
| 72–80 | 👀 Review | Walks you through `git diff`, you leave comments, he merges | |
| 80–90 | 🚀 Demo | 3-minute demo, you score it on the page | |

**If you're running behind:** shorten the power-ups. Show level 1 and level 2 from `DIR=solution`, and only have Ali do level 3,
since the agent loop is the core idea. Don't cut tests or review: they're what make this about software engineering, not only AI.

## Things to say along the way

- **Tokens:** level 1 prints tokens per second. The model predicts one word-piece at a time, and that's all it does.
- **Tools and maths:** without the `calculate` tool, the model said `347193587`, but the right answer is `353345247`.
- **Tool descriptions are prompts:** the AI picks tools only from their descriptions. Make one vague and see what happens.
- **Small vs. big model:** this one has 3 billion parameters and runs on a laptop CPU. Cursor's models are about 100× bigger, but the loop is the same.
- **Why we can't test the AI exactly:** it gives a different answer each time, so we test the code around it. That's real engineering judgement.

- **Fintech (with the Finny track):** the AI must never do the money maths itself. A real test found the AI
  correctly *calling* `budget_split` but then swapping the numbers in its reply. Fix: simpler tool output
  (`needs`/`wants`/`savings`) + re-test. Good story: *"the code was right, the AI still got it wrong"*.
  Also why Finny says *"education, not financial advice"*: AI products in finance have rules too.

## If something goes wrong

- **`Connection refused` (local mode):** Ollama isn't running. Start it with `ollama serve`.
- **First reply is slow (~10 s):** the model is loading into memory. Later replies are faster.
- **The AI ignores a tool or makes up a result:** small models do this. Good discussion point: move the rule into Python,
  as `skill_check` does in `level4_dungeon.py`.
- **Level 3 prints `not implemented yet`:** that's the TODO he still needs to fill in.
