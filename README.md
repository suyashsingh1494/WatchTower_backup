# 🛰️ Job Search Assistant: Command Center HQ

Welcome to the root repository for the **Job Search Assistant**. This repository contains the entire agentic workspace, including the core automation engines, persona definitions, and agile tracking.

## 📁 Directory Structure
- **[team/](team/)**: The primary workspace containing all code and dashboards.
  - `team/personas/`: Definitions and system prompts for each agent.
  - `team/agile/`: The "Source of Truth" for tasks, requirements, and status.
  - `team/fleet_orchestrator.py`: The main engine powering agent collaboration.
- **[.agents/](.agents/)**: System-level skills and instructions for the Antigravity agent.
- **[requirements.txt](requirements.txt)**: Global dependency manifest for portability.

## 🚀 Getting Started (Initial Setup)

For first-time setup on a new machine:

1. **Clone & Environment**:
   ```bash
   git clone [REPO_URL]
   cd "Job Search Assistant"
   python3 -m venv team/.venv
   source team/.venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Configure Telegram**:
   - Create a `.env` in the `team/` directory (copy from `team/.env.example`).
   - Run the helper to find your **Chat ID**:
     ```bash
     python3 team/utils/telegram_helper.py
     ```

3. **Run the Fleet**:
   ```bash
   python3 team/fleet_orchestrator.py
   ```

## 📋 Agile Workflow & Design
- **System Design**: Full blueprints available in [team/agile/SYSTEM_DESIGN_FULL.md](team/agile/SYSTEM_DESIGN_FULL.md).
- **Kanban**: Active task tracking in [team/agile/KANBAN.md](team/agile/KANBAN.md).

## 💻 Cross-Laptop Automation
For instructions on hosting the UI at `suyashsingh.com` and setting up `cron` jobs on a secondary laptop, refer to **[team/DEPLOYMENT.md](team/DEPLOYMENT.md)**.
