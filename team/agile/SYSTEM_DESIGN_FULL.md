# 🏗️ System Design: End-to-End Command Center

**Version**: 1.0 (Operational)  
**Project**: Job Search Command Center (Watchtower)  
**Architect**: Agent Fleet & Antigravity  

## 1. Requirements

### Functional Requirements
- **FR1 (Ingestion)**: Crawl 50+ company career boards every 6 hours (Greenhouse, Lever, Ashby).
- **FR2 (Persistence)**: Stoic historical record of all job postings to avoid notification fatigue.
- **FR3 (Intelligence)**: Curate and dispatch daily Data Engineering interview drills at 9:00 AM.
- **FR4 (Evaluation)**: (Planned) Match job descriptions against user resume using local Ollama fleet.
- **FR5 (Visualization)**: Render a high-fidelity, dark-mode dashboard for job tracking and interview preparation.
- **FR6 (Orchestration)**: Command-and-control via Telegram bot with multi-agent personas.

### Non-Functional Requirements
- **NFR1 (Privacy)**: Local-first architecture. All PII (Resume, Cookies, Chat History) stays on user hardware.
- **NFR2 (Latency)**: Static site dashboards for <50ms page loads on mobile/desktop.
- **NFR3 (Resilience)**: Retries and exponential backoff for Telegram and Crawler requests.
- **NFR4 (Extensibility)**: Decoupled design allows adding new ATS scrapers or agents without downtime.

---

## 2. High-Level Architecture

```mermaid
graph TD
    subgraph "External World"
        G[Greenhouse/Lever APIs]
        T[Telegram API]
        GP[GitHub Pages]
    end

    subgraph "Local Fleet Command"
        FO[Fleet Orchestrator]
        CW[Watchtower Crawler]
        PE[Prep Engine]
        OL[Ollama Llama3]
        BD[Dashboard Builder]
    end

    subgraph "Persistence"
        DB1[(jobs.db)]
        DB2[(prep_history.db)]
        KB[question_bank.py]
    end

    %% Ingestion Flow
    G --> CW
    CW --> DB1
    
    %% Orchestration Flow
    FO <--> T
    FO --> CW
    FO --> OL
    FO --> PE
    
    %% Intelligence Flow
    PE --> DB2
    PE --> KB
    
    %% UI Flow
    DB1 & KB --> BD
    BD --> GP
```

---

## 3. Component Deep Dive

### 3.1 Fleet Orchestrator (`fleet_orchestrator.py`)
the system's "Brain." It manages state, routes commands from Telegram (e.g., `/crawl`, `/prep`), and manages the multi-agent persona context.
- **Communication**: Polling-based Telegram interaction.
- **Intelligence**: Bridges local LLM (Ollama) to user requests for technical guidance.

### 3.2 Watchtower Engine (`crawler.py`)
A specialized ingestion layer that converts unstructured career boards into structured data.
- **Logic**: Async requests to ATS public APIs.
- **Filtering**: Semantic keyword matching to filter for Senior/Staff Data Engineering roles.
- **Deduplication**: Hash-based tracking (`SHA256`) of company + link.

### 3.3 Intelligence Engine (`prep_engine.py` & `build_dashboards.py`)
Manages the user's technical preparation timeline.
- **Scheduler**: Triggers daily drills via background thread.
- **Templating**: Uses a custom Python engine to convert `question_bank.py` into high-performance HTML/CSS for the dashboard.

---

## 4. Data Model Design

### Table: `jobs`
| Field | Type | Description |
|---|---|---|
| `id` | INTEGER | Primary Key |
| `company` | TEXT | Company handle (e.g., 'openai') |
| `title` | TEXT | Job Title |
| `link` | TEXT | Direct link to ATS |
| `hash` | TEXT | SHA256 unique ID |
| `notified` | BOOLEAN | Notification state |
| `created_at`| TIMESTAMP | Ingestion time |

### Table: `prep_history`
| Field | Type | Description |
|---|---|---|
| `user_id` | TEXT | Identifier |
| `question_id`| TEXT | Reference to bank ID |
| `topic` | TEXT | Category (DSA, SQL, SD) |
| `sent_at` | TIMESTAMP | Timestamp |

---

## 5. Deployment & Automation

### Hosting Strategy
- **Backend Host**: Secondary laptop running 24/7 (Local Cron/Python).
- **Frontend Host**: GitHub Pages (Static hosting on `suyashsingh.com/*`).
- **Tunneling**: Telegram acts as the secure tunnel to the local machine, removing the need for `ngrok` or open ports.

### Automation Schedule
| Task | Frequency | Trigger |
|---|---|---|
| Job Crawling | 6 Hours | Cron / Local Thread |
| Daily Drills | Daily (9am)| Local Thread |
| UI Build | Post-Crawl | `build_dashboards.py` |

---

## 6. Trade-off Analysis

| Choice | Pro | Con |
|---|---|---|
| **SQLite** | Zero config, single-file, highly portable. | Limited concurrent writes (not an issue for 1 user). |
| **Static HTML** | Native performance, easy for mobile, free hosting. | No real-time data without a rebuild. |
| **Local LLM** | 100% Privacy, zero cost per token, offline capable. | Requires dedicated hardware (VRAM). |
| **Telegram UI** | Instant notifications, no custom app needed, built-in security. | Limited UI flexibility compared to React. |

---

## 7. Future Scaling Considerations
1. **Vector Storage**: As the Intelligence Hub passes 1,000 questions, we will migrate to **ChromaDB** for semantic search.
2. **Horizontal Crawling**: If rate limits hit, we will move to a proxy-rotated fleet of scrapers.
3. **Headless Browser**: To support Workday/Oracle boards, we will implement **Playwright** integration.
