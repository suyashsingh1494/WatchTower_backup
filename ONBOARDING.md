# 🛰️ Onboarding Guide: Dual-Machine Automation

Follow these steps to successfully migrate and run the **Job Search Assistant** ("Watchtower") on your secondary laptop.

## 1. Prerequisites

Ensure your secondary laptop has the following installed:
- **Python 3.9+**: [python.org](https://www.python.org/downloads/)
- **Git**: [git-scm.com](https://git-scm.com/downloads)
- **Ollama**: [ollama.com](https://ollama.com/) (Required for Agent Fleet intelligence)

---

## 2. Initial Setup

### Step A: Clone the Repository
Open your terminal and clone the project:
```bash
git clone https://github.com/isuyash14/team.git "Job Search Assistant"
cd "Job Search Assistant"
```

### Step B: Create Virtual Environment
```bash
# Initialize venv inside the team folder
python3 -m venv team/.venv

# Activate the venv
source team/.venv/bin/activate

# Install all dependencies from the root manifest
pip install -r requirements.txt
```

### Step C: Environment Variables
Copy the template and fill in your Telegram credentials:
```bash
cp team/.env.example team/.env
# Edit team/.env and add your dual-bot credentials:
# DEV_BOT_TOKEN="your_token"
# DEV_CHAT_ID="your_group_or_private_id"
# UPDATES_BOT_TOKEN="your_updates_token"
# UPDATES_CHAT_ID="your_alerts_chat_id"
# OLLAMA_MODEL="llama3:8b"
```

---

## 3. Local Intelligence (Ollama)

The Agent Fleet uses a local LLM for technical prep and job matching.
1. Start the Ollama application.
2. Download the default model:
   ```bash
   ollama pull llama3:8b
   ```

---

## 4. Run the Fleet

The `fleet_orchestrator.py` now handles both Telegram pooling and scheduled internal tasks (like crawling and daily pulses). You no longer need `cron`.
Run it in a persist terminal session (like `tmux` or `screen`):

```bash
cd "Job Search Assistant"
source team/.venv/bin/activate
python3 team/fleet_orchestrator.py
```

Optional: To serve the live Wiki dashboard to your mobile device, open another terminal:
```bash
python3 team/serve_fleet.py
```

---

## 5. Health Check: Verification

Run these commands to verify the system is ready:
- **Crawler Test**: `team/.venv/bin/python team/watchtower/test_send_one.py` (Should send a test job to Telegram).
- **Prep Test**: `team/.venv/bin/python team/interview_prep/send_daily.py` (Should send a daily drill to Telegram).

> [!TIP]
> **Data Migration**: If you want to keep your existing job history, copy the `team/watchtower/jobs.db` file from your main machine to the new laptop's `team/watchtower/` directory.
