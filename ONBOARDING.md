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
# Edit team/.env and add:
# TELEGRAM_BOT_TOKEN="your_bot_token"
# TELEGRAM_CHAT_ID="your_chat_id"
```

---

## 3. Local Intelligence (Ollama)

The Agent Fleet uses a local LLM for technical prep and job matching.
1. Start the Ollama application.
2. Download the default model:
   ```bash
   ollama pull llama3:8b
   ```
3. Test connectivity by running the fleet (optional):
   ```bash
   python3 team/fleet_orchestrator.py
   ```

---

## 4. Scheduling Automation (Cron)

To keep the system autonomous 24/7, set up a `cron` task to handle scraping and daily drills.

1. Open your crontab editor:
   ```bash
   crontab -e
   ```
2. Add the following lines (Adjust `/YOUR/PATH/TO/` to match your actual folder location):

```bash
# [PROJECT ROOT]: /YOUR/PATH/TO/Job Search Assistant

# 1. Run Job Crawler every 6 hours
0 */6 * * * cd "/YOUR/PATH/TO/Job Search Assistant" && team/.venv/bin/python team/watchtower/crawler.py >> team/logs/cron.log 2>&1

# 2. Run Daily Interview Prep at 9:00 AM
0 9 * * * cd "/YOUR/PATH/TO/Job Search Assistant" && team/.venv/bin/python team/interview_prep/send_daily.py >> team/logs/cron.log 2>&1
```

---

## 5. Health Check: Verification

Run these commands to verify the system is ready:
- **Crawler Test**: `team/.venv/bin/python team/watchtower/test_send_one.py` (Should send a test job to Telegram).
- **Prep Test**: `team/.venv/bin/python team/interview_prep/send_daily.py` (Should send a daily drill to Telegram).

> [!TIP]
> **Data Migration**: If you want to keep your existing job history, copy the `team/watchtower/jobs.db` file from your main machine to the new laptop's `team/watchtower/` directory.
