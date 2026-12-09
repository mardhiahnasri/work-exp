# START HERE: AI Agent Hackathon setup

The order to do things in, from setup to clean-up.
The AI runs in OpenAI's cloud, so each laptop only needs the kit and your OpenAI API key.

---

## 1. Before you leave home

- [ ] Check the AI works on your laptop:
  ```bash
  cd ~/Development/work-exp/ai-agent && make check
  ```
  It should end with `Using gpt-4.1-mini on OpenAI: OK`.
- [ ] On [platform.openai.com](https://platform.openai.com), check the key's project has a **spending limit** (a few dollars is plenty for 90 minutes).
- [ ] Open `~/Development/work-exp/overview.html` in a browser and click **↺ RESET** next to the badges, so Ali starts at 0 XP.

---

## 2. At the office: get the kit onto Ali's laptop (Windows + Ubuntu WSL)

**On your laptop**, share the zip (both laptops on the same Wi-Fi). Leave it running:
```bash
hostname -I                                                    # your IP: the first number it prints
cd ~/Development/work-exp/share && python3 -m http.server 8000
```

**On Ali's laptop**, open the **Ubuntu (WSL)** terminal, not PowerShell. Replace `<IP>` with your IP:

- [ ] Install the basics (one-off; skip if already installed):
  ```bash
  sudo apt update && sudo apt install -y make python3-venv
  ```
- [ ] Download and unzip the kit:
  ```bash
  cd ~ && curl -O http://<IP>:8000/ai-agent.zip
  python3 -m zipfile -e ai-agent.zip . && cd ai-agent
  ```
- [ ] Set it up. **You** paste the API key when it asks (it won't show on screen):
  ```bash
  make setup
  ```
  ✅ It should finish with `Using gpt-4.1-mini on OpenAI: OK`
- [ ] Open the folder in Cursor (from the same WSL terminal):
  ```bash
  cursor .
  ```
  Check Cursor shows the `starter/` and `solution/` folders.
- [ ] **Back on your laptop:** press **Ctrl+C** in the `http.server` terminal.

---

## 3. Run the session (90 min)

Present from `overview.html`. Follow `SCRIPT.md`. Ali types everything in his WSL terminal, inside `~/ai-agent`.

| Time | Level | Ali runs |
|---|---|---|
| 0–15 | 👩‍💻 The job (you explain) | |
| 15–20 | 🎫 Ticket | |
| 20–25 | 📐 Design | |
| 25–35 | ⚡ Power-ups | `make level1` · `make level2` · `make level3` |
| 35–65 | 🛠️ Hack | **Fintech track:** edit `starter/finance_agent.py` → `make finance` · other tracks: `starter/my_agent.py` → `make hack` |
| 65–72 | 🧪 Test | `make test` |
| 72–80 | 👀 Review | walks you through his code in Cursor |
| 80–90 | 🚀 Demo | `make finance` (or `make hack`) |

Stuck? The finished version of any level runs with `DIR=solution`, e.g. `make level3 DIR=solution`.

---

## 4. After the session

- [ ] **On Ali's laptop**, delete your key:
  ```bash
  cd ~/ai-agent && make forget-key
  ```
- [ ] To be extra safe, delete or rotate the key on platform.openai.com afterwards.

---

## If something goes wrong

| Problem | Fix |
|---|---|
| `curl` can't reach `<IP>` | Check both laptops are on the same Wi-Fi and the IP is right. If the office network blocks it, copy `share/ai-agent.zip` over another way (USB, email it to yourself), or let Ali use your laptop (run everything in `~/Development/work-exp/ai-agent`). |
| `make: command not found` / `No module named venv` | Run the `sudo apt install -y make python3-venv` step on his laptop. |
| `401 Unauthorized` | The key is wrong. Run `make forget-key`, then `make setup` and paste it again. |
| `429 Too Many Requests` | The spending limit or rate limit was hit. Check billing on platform.openai.com. |
| Level 3 says `not implemented yet` (and the AI makes up a wrong number) | That's the TODO Ali has to fill in. The wrong number is a good talking point. |
| The AI makes up a result or ignores a tool | Good talking point: move the rule into Python (see `skill_check` in `solution/tools.py`). |

More detail and talking points: `ai-agent/README.md`.
