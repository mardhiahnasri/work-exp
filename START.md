# START HERE: AI Agent Hackathon setup

The order to do things in, from setup to clean-up.
In the commands, replace `<IP>` with your laptop's IP from step 2.

---

## 1. Before you leave home

- [ ] Check the AI works on your laptop:
  ```bash
  cd ~/Development/work-exp/ai-agent && make check
  ```
  It should end with `Using qwen2.5:3b on this laptop: OK`.
- [ ] Open `~/Development/work-exp/overview.html` in a browser and click **↺ RESET** next to the badges, so Ali starts at 0 XP.

---

## 2. At the office: your laptop (the AI server)

- [ ] **Connect to the office Wi-Fi** (the same network as Ali's laptop).
- [ ] **Let other laptops use your Ollama:**
  ```bash
  sudo systemctl edit ollama
  ```
  In the editor, add these 2 lines, then save and close:
  ```
  [Service]
  Environment="OLLAMA_HOST=0.0.0.0"
  ```
  Then:
  ```bash
  sudo systemctl restart ollama
  ```
- [ ] **Get your IP** (the first number it prints, e.g. `192.168.1.20`):
  ```bash
  hostname -I
  ```
- [ ] **Share the kit** (a zip of the `ai-agent` folder). Leave this running:
  ```bash
  cd ~/Development/work-exp/share && python3 -m http.server 8000
  ```

---

## 3. At the office: Ali's laptop (Windows + Ubuntu WSL)

Open the **Ubuntu (WSL)** terminal, not PowerShell.

- [ ] Install the basics (one-off; skip if already installed):
  ```bash
  sudo apt update && sudo apt install -y make python3-venv
  ```
- [ ] Download and unzip the kit:
  ```bash
  cd ~ && curl -O http://<IP>:8000/ai-agent.zip
  python3 -m zipfile -e ai-agent.zip . && cd ai-agent
  ```
- [ ] Set it up and connect it to your laptop:
  ```bash
  make client SERVER=<IP>
  ```
  ✅ It should finish with `Using qwen2.5:3b on http://<IP>:11434: OK`
- [ ] Open the folder in Cursor (from the same WSL terminal):
  ```bash
  cursor .
  ```
  Check Cursor shows the `starter/` and `solution/` folders.
- [ ] **Back on your laptop:** press **Ctrl+C** in the `http.server` terminal to stop sharing the zip.

---

## 4. Run the session (90 min)

Present from `overview.html`. Ali types everything in his WSL terminal, inside `~/ai-agent`.

| Time | Level | Ali runs |
|---|---|---|
| 0–15 | 👩‍💻 The job (you explain) | |
| 15–20 | 🎫 Ticket | |
| 20–25 | 📐 Design | |
| 25–30 | 🌿 Branch | `cd starter && git init -b main && git add . && git commit -m "Starter code" && git switch -c HACK-1-my-agent && cd ..` |
| 30–40 | ⚡ Power-ups | `make level1` · `make level2` · `make level3` |
| 40–65 | 🛠️ Hack | **Fintech track:** edit `starter/finance_agent.py` → `make finance` · other tracks: `starter/my_agent.py` → `make hack` |
| 65–72 | 🧪 Test | `make test` |
| 72–80 | 👀 Review | `cd starter && git diff main` → `git switch main && git merge HACK-1-my-agent` |
| 80–90 | 🚀 Demo | `make finance` (or `make hack`) |

Stuck? The finished version of any level runs with `DIR=solution`, e.g. `make level3 DIR=solution`.

If Git asks *"Please tell me who you are"* on his first commit, run:
```bash
git config --global user.name "Ali" && git config --global user.email "ali@example.com"
```

---

## 5. After the session: your laptop

- [ ] **Turn off sharing**, so other people on the Wi-Fi can't use your Ollama:
  ```bash
  sudo systemctl revert ollama && sudo systemctl restart ollama
  ```

---

## If something goes wrong

| Problem | Fix |
|---|---|
| `curl` or `make client` can't reach `<IP>` | Check both laptops are on the same Wi-Fi and the IP is right. Run `hostname -I` again. If it's still blocked, the office network stops laptops talking to each other: **let Ali use your laptop instead** (run everything in `~/Development/work-exp/ai-agent`). |
| `Connection refused` on port 11434 | The Ollama sharing step didn't apply. Run `sudo systemctl restart ollama` again. |
| `make: command not found` / `No module named venv` | Run the `sudo apt install -y make python3-venv` step on his laptop. |
| First reply is slow (~10 s) | The model is loading. Later replies are faster. |
| Level 3 says `not implemented yet` | That's the TODO Ali has to fill in. |
| The AI makes up a result or ignores a tool | Small models do this. It's a good talking point: move the rule into Python (see `skill_check` in `solution/level4_dungeon.py`). |

More detail and talking points: `ai-agent/README.md`.
