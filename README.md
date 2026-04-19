# Agent Fleet: Agile Development System

Welcome to your autonomous development team. This system coordinates four specialized agents (PM, Backend, Frontend, and QA) to manage your projects using an Agile workflow.

## 📁 Directory Structure
- `personas/`: Definitions and system prompts for each agent.
- `agile/`: The "Source of Truth" for tasks, requirements, and status.
  - [Full System Design](agile/SYSTEM_DESIGN_FULL.md)
- `utils/`: Helper scripts for Telegram integration.
- `fleet_orchestrator.py`: The main engine that powers the agent collaboration.

## 🚀 Getting Started

### 1. Configure Telegram
- Open `@BotFather` on Telegram and create a new bot. Copy the **Token**.
- Add the bot to your group chat.
- Create a `.env` file in this directory (copy from `.env.example`).
- Run the helper to find your **Chat ID**:
  ```bash
  source .venv/bin/activate
  python3 utils/telegram_helper.py
  ```
- Paste the Chat ID into your `.env`.

### 2. Start Ollama
Ensure your local Ollama server is running. You can verify it by running:
```bash
ollama list
```
The system defaults to `llama3:8b`. You can change this in `.env`.

### 3. Run the Fleet
To start a collaboration session based on the current backlog:
```bash
python3 fleet_orchestrator.py
```

## 📋 Agile Workflow
1. **Manager (You)**: Add requirements to `agile/BACKLOG.md`.
2. **PM Agent**: Breaks requirements into tasks in `agile/KANBAN.md`.
3. **Execution**: Run `fleet_orchestrator.py` to have the agents discuss and plan the implementation in your Telegram group.
4. **Validation**: The QA agent will propose a test plan.
5. **Approval**: You review the discussion and code, then mark tasks as "Done" in the Kanban board.

## 📦 Deployment & Hosting

For detailed instructions on how to:
- Move this entire system to a secondary laptop.
- Set up automated scraping and notifications via `cron`.
- Host the UI on `suyashsingh.com/job-search` and `suyashsingh.com/intelligence-hub`.

Please refer to [DEPLOYMENT.md](DEPLOYMENT.md).
