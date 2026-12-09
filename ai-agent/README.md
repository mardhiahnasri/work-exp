# AI Agent Mini Hackathon (90 min)

A mini sprint that follows a software engineer's real week: ticket → design → build → test → review → demo.
The thing Ali builds is an AI agent that uses OpenAI (`gpt-4.1-mini`). The key lives in `.env`, which `make setup` writes.
Present from `../overview.html`, which has one section per phase. Your speaking notes are in `../SCRIPT.md`.

- `starter/`: Ali's copy, with gaps to fill in. `solution/`: the finished versions.
- **Power-ups 1–3** (`level1`–`level3`) show what's under the hood: plain HTTP requests to OpenAI, and the agent loop
  written by hand.
- **Level 4, Finny and the hackathon template** use the **OpenAI Agents SDK**, which runs that same loop for you.
  The story for Ali: *"now you know how it works, here's the tool real teams use."*
- **💰 Fintech track (recommended, Ali likes fintech):** `finance_agent.py` is *Finny*, a finance coach for teens in RM.
  The starter version has one working tool (`compound_interest`). Ali writes `savings_plan` and `budget_split` and adds tests in
  `test_finance_agent.py`. Run it with `make finance` (finished version: `make finance DIR=solution`).
- Other ideas: `my_agent.py` is a blank template (`make hack`), tested by `test_my_agent.py`.

## The day before

```bash
cd ~/Development/work-exp/ai-agent
make check                      # should say: Using gpt-4.1-mini on OpenAI: OK
make finance DIR=solution       # practice run
make test DIR=solution          # 7 tests pass
```

To use a different model, add `OPENAI_MODEL=...` to `.env`.

## On Ali's laptop (Windows with Ubuntu in WSL)

See `../START.md` section 2. In short: download the zip from your laptop, unzip it, then `make setup` and paste the key.
Keep the files inside WSL (`~/ai-agent`), not on `C:`, and open them with `cursor .` from the WSL terminal.
After the session: `make forget-key`.

## Run sheet

| Time | Phase | Ali does | Command |
|---|---|---|---|
| 0–15 | 👩‍💻 The job | You explain what software engineers do and walk through a normal week | (page section 0) |
| 15–20 | 🎫 Ticket | Reads HACK-1, picks a track | |
| 20–25 | 📐 Design | Clicks through the agent diagram, sketches his own agent on paper | |
| 25–35 | ⚡ Power-ups | Runs level 1 (reads the raw JSON), fixes level 2's memory, fills in level 3's 2 lines | `make level1/2/3` |
| 35–65 | 🛠️ Hack | Writes 2 tools in `finance_agent.py` (or personality + tools in `my_agent.py`) | `make finance` |
| 65–72 | 🧪 Test | Writes a test for each of his tools | `make test` |
| 72–80 | 👀 Review | Walks you through his code in Cursor, you ask questions | |
| 80–90 | 🚀 Demo | 3-minute demo, you score it on the page | |

**If you're running behind:** shorten the power-ups. Show level 1 and level 2 from `DIR=solution`, and only have Ali do level 3,
since the agent loop is the core idea. Don't cut tests or review: they're what make this about software engineering, not only AI.

## Things to say along the way

- **Tokens:** level 1 prints the `usage` from the raw JSON. The model predicts one word-piece (token) at a time, and that's
  all it does. OpenAI charges per token.
- **API keys:** the key is like a password that costs money. It lives in `.env`, never in the code or on GitHub.
- **Tools and maths:** without the `calculate` tool, GPT-4.1-mini answered `48291 * 7317` wrong 3 times out of 3, with a
  different wrong number each time (right answer: `353345247`). The unfinished starter of level 3 also makes one up.
- **Tool descriptions are prompts:** with the SDK, the AI reads each function's **docstring** to decide when to use it.
  Make one vague and see what happens.
- **SDK vs. by hand:** Power-up 3 is the loop by hand; `Runner.run_sync` in the SDK does the same thing. Cursor runs this loop too.
- **Why we can't test the AI exactly:** it gives a different answer each time, so we test the code around it. That's real engineering judgement.
- **Fintech (with the Finny track):** the AI must never do the money maths itself. In an earlier test, a small model
  correctly *called* `budget_split` but then swapped the numbers in its reply. Fix: simpler tool output
  (`needs`/`wants`/`savings`) + re-test. Good story: *"the code was right, the AI still got it wrong"*.
  Also why Finny says *"education, not financial advice"*: AI products in finance have rules too.

## If something goes wrong

- **`401 Unauthorized`:** the key in `.env` is wrong. `make forget-key`, then `make setup`.
- **`429`:** spending limit or rate limit hit. Check billing on platform.openai.com.
- **The AI ignores a tool or makes up a result:** good discussion point. Move the rule into Python,
  as `skill_check` does in `level4_dungeon.py`.
- **Level 3 prints `not implemented yet`:** that's the TODO he still needs to fill in.
