# Project WatchTower

**Version**: 2.0 (Phase 3 — Production Hardened)
**Status**: Active
**Author**: Suyash Singh
**Repository**: `isuyash14/WatchTower`

---

## Overview

**WatchTower** is a personal, AI-powered career intelligence platform built on a dual-bot Telegram architecture. It operates as a persistent background daemon that continuously monitors 50+ top-tier company job boards, surfaces relevant engineering roles, and delivers daily interview preparation drills — all delivered through a conversational Telegram interface powered by a locally-running large language model (LLM).

The system is built around a team of AI agent *personas* — each with a distinct role and personality — that communicate directly with the user inside a private Telegram group, simulating a real engineering team standup. This transforms raw job market data into a proactive, human-feeling workflow.

---

## Core Capabilities

| Capability | Description |
|---|---|
| **Automated Job Crawling** | Scans 50+ companies across Greenhouse, Lever, and Ashby ATS every hour during business hours (04:00–19:00) |
| **Intelligent Deduplication** | Stores discovered jobs in a local SQLite database; never surfaces the same role twice |
| **LLM-Powered Summaries** | Uses local Ollama (`llama3:8b`) to generate natural-language job match summaries |
| **Daily Interview Prep** | Sends a daily interview drill to the Telegram group every afternoon at 13:00 |
| **Evening Intelligence Digest** | Delivers a company-specific intel report to the group every evening at 18:00 |
| **Interactive Bot Commands** | Responds to slash commands (`/intel`, `/pulse`, `/prep`, `/status`, `/backlog`) |
| **Context-Aware Conversations** | Maintains a rolling conversation history via `ContextManager` to inform LLM responses |
| **Graceful Shutdown** | Handles `SIGINT`/`SIGTERM` safely to prevent SQLite data corruption |
| **Structured Logging** | All activity is written to `team/logs/watchtower.log` for debugging and auditing |

---

## Architecture

WatchTower runs as a single persistent process (`fleet_orchestrator.py`) that spawns three internal threads:

```
fleet_orchestrator.py (Main Process)
│
├── Thread 1: Dev Bot Poller
│     └─ Polls WatchTowerTeam_bot for user commands
│
├── Thread 2: Updates Bot Poller
│     └─ Polls WatchTowerLive_Bot for job alert delivery
│
└── Thread 3: Auto Scheduler
      ├─ Hourly: Job board crawl (04:00–19:00)
      ├─ 13:00: Interview prep drill
      └─ 18:00: Company intelligence report
```

### Module Structure

```
WatchTower/
├── README.md                      # Project index
├── ONBOARDING.md                  # Machine setup guide
├── PROJECT.md                     # This document
├── requirements.txt               # Python dependency manifest
└── team/
    ├── fleet_orchestrator.py      # Main entry point & thread manager
    │
    ├── core/                      # Shared infrastructure layer
    │   ├── config.py              # .env loading & logging setup
    │   ├── llm.py                 # Ollama LLM engine + rate limiting semaphore
    │   └── companies.py           # Target company registry (Greenhouse, Lever, Ashby)
    │
    ├── watchtower/                # Job crawling engine
    │   ├── crawler.py             # ATS-specific scrapers (Greenhouse, Lever, Ashby)
    │   └── storage.py             # SQLite schema, read/write, deduplication
    │
    ├── interview_prep/            # Preparation engine
    │   └── prep_engine.py         # Company-specific interview playbook generator
    │
    ├── utils/                     # Shared utilities
    │   ├── context_manager.py     # Thread-safe rolling chat history
    │   ├── wiki_builder.py        # Auto-generates static HTML knowledge wiki
    │   └── register_commands.py   # Registers slash commands with Telegram Bot API
    │
    ├── personas/                  # Agent personality definitions
    │   ├── pm.md                  # Adam Posner — Product Manager
    │   ├── backend.md             # Sundar Piccho — Intelligence (Backend)
    │   ├── frontend.md            # Marc-Z — Frontend & Dashboard
    │   ├── erick.md               # Erick Sabastian — Data Visualization
    │   ├── qa.md                  # Jensen H. — Quality Assurance
    │   └── system.md              # Default system persona fallback
    │
    ├── agile/                     # Project tracking
    │   ├── KANBAN.md              # Active sprint board
    │   ├── BACKLOG.md             # Feature & bug backlog
    │   └── SYSTEM_DESIGN_FULL.md  # Full architecture specification
    │
    ├── logs/
    │   └── watchtower.log         # Persistent structured log output
    │
    ├── notify.py                  # CLI utility to send one-off Telegram messages
    └── serve_fleet.py             # Local HTTP server for the live wiki dashboard
```

---

## The Agent Team

WatchTower routes all Telegram output through a team of specialized personas, giving each automated message a specific identity and tone.

| Persona | Role | Telegram Name |
|---|---|---|
| **Adam Posner** | Product Manager. Owns the crawl schedule, announces starts/completions, tracks backlog. | `Product Manager (Adam)` |
| **Sundar Piccho** | Intelligence Engineer. Runs Ollama queries, generates summaries, handles `/intel` and `/pulse`. | `Sundar Piccho [Intelligence]` |
| **Erick Sabastian** | Visualization Lead. Generates charts, company playbooks, and insight reports. | `Erick (Viz)` |
| **Marc-Z** | Frontend Engineer. Maintains the live HTML wiki dashboard. | `Marc-Z [Frontend]` |
| **Jensen H.** | QA Lead. Validates crawl results, monitors health, reports anomalies. | `Jensen H. [QA]` |

---

## Bot Architecture

The system operates two separate Telegram bots with distinct responsibilities:

| Bot | Environment Variable | Responsibility |
|---|---|---|
| **WatchTowerTeam Bot** | `DEV_BOT_TOKEN` / `DEV_CHAT_ID` | Primary dev group — receives commands, sends agent persona messages |
| **WatchTowerLive Bot** | `UPDATES_BOT_TOKEN` / `UPDATES_CHAT_ID` | Delivery channel — posts raw job match alerts from crawler runs |

This separation ensures operational chatter (agent conversations, command responses) remains isolated from the high-volume job alert feed.

---

## Supported Commands

| Command | Description |
|---|---|
| `/intel [company]` | Generates a full LLM-powered company intelligence brief |
| `/pulse` | Sundar delivers an AI-generated current job market pulse report |
| `/prep [company]` | Erick runs a targeted interview preparation playbook |
| `/status` | Reports current fleet health, last crawl time, and job count |
| `/backlog` | Lists open items from `agile/BACKLOG.md` |
| `/add [task]` | Appends a new item to the project backlog |
| `/stats` | Displays aggregate database statistics (total jobs by company, etc.) |

---

## Technology Stack

| Component | Technology |
|---|---|
| **Language** | Python 3.9+ |
| **LLM (Local)** | Ollama (`llama3:8b` — runs fully offline on Apple Silicon) |
| **Messaging** | Telegram Bot API (two-bot architecture via `requests`) |
| **Database** | SQLite 3 (zero-dependency, embedded, persisted to `watchtower/jobs.db`) |
| **Job Sources** | Greenhouse ATS, Lever ATS, Ashby ATS |
| **Concurrency** | Python `threading` (3 daemon threads + main poller loop) |
| **Rate Limiting** | `threading.BoundedSemaphore` on Ollama API calls |
| **HTTP** | `requests.Session()` (persistent connection pooling on crawler) |
| **Config** | `python-dotenv` (`.env` file in `team/`) |
| **Logging** | Python `logging` module → `team/logs/watchtower.log` |

---

## Security

- **Input Sanitization**: All incoming Telegram message text is processed through `sanitize_input()` before being passed to SQLite or Ollama. Strips null bytes and blocks raw SQL pragma/destructive command patterns.
- **Credential Isolation**: All tokens and IDs are stored exclusively in `team/.env` which is excluded from version control via `.gitignore`.
- **Local LLM**: Intelligence queries never leave the machine. Ollama runs entirely offline on-device.

---

## Running the System

### First-Time Setup
```bash
# 1. Install dependencies
python3 -m venv team/.venv
source team/.venv/bin/activate
pip install -r requirements.txt

# 2. Configure credentials
cp team/.env.example team/.env
# Fill in DEV_BOT_TOKEN, DEV_CHAT_ID, UPDATES_BOT_TOKEN, UPDATES_CHAT_ID

# 3. Pull the LLM model
ollama pull llama3:8b
```

### Starting the Fleet
```bash
# Run in a persistent session (tmux / screen recommended)
source team/.venv/bin/activate
python3 team/fleet_orchestrator.py

# Optional: Serve the live wiki dashboard on your local network
python3 team/serve_fleet.py
```

### Sending a Manual Notification
```bash
team/.venv/bin/python team/notify.py "Persona Name" "Your message here"
```

### Stopping Safely
Press `Ctrl+C` or send `SIGTERM`. The graceful shutdown handler will close all threads cleanly before exit.

---

## Data Flow

```
[Telegram User Command]
        │
        ▼
fleet_orchestrator.py → sanitize_input() → handle_message()
        │
        ├─ /intel, /pulse    → core/llm.py (LLMEngine.ask()) → Ollama → Telegram
        ├─ /prep             → interview_prep/prep_engine.py → Telegram
        ├─ /status, /stats   → watchtower/storage.py → Telegram
        └─ /add, /backlog    → agile/BACKLOG.md → Telegram

[Auto Scheduler Trigger]
        │
        ├─ Hourly Crawl      → core/companies.py → watchtower/crawler.py → storage.py → Telegram
        ├─ 13:00 Prep        → interview_prep/ → Telegram
        └─ 18:00 Digest      → core/llm.py → Telegram
```

---

## Logs & Observability

All activity is written to `team/logs/watchtower.log`:

```
2026-04-19 18:00:00,123 [INFO] Auto-Scheduler: Starting evening intel digest.
2026-04-19 18:00:01,456 [INFO] Crawl starting: 50 Greenhouse, 11 Lever, 0 Ashby targets.
2026-04-19 18:00:45,789 [INFO] Crawl complete. 12 new jobs found.
2026-04-19 18:00:46,012 [ERROR] Error sending to Telegram: Connection timeout.
```

---

*WatchTower is a personal project and is not affiliated with any ATS provider or Telegram.*
