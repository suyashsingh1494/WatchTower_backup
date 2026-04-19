# System Design: Project Watchtower

**Architect**: Satya Bandiya (Backend Engineer)
**Status**: PROPOSED
**Description**: Technical design for a distributed job crawler with state persistence and Telegram integration.

## 🏗 High-Level Architecture
```mermaid
graph TD
    A[Scheduler] --> B[Crawler Engine]
    B --> C{ATS Type?}
    C -- Greenhouse --> D[Greenhouse API Parser]
    C -- Lever --> E[Lever API Parser]
    C -- Custom --> F[BS4 Scraper]
    D & E & F --> G[Job Filter]
    G --> H[Persistence: SQLite]
    H --> I[Notification Service]
    I --> J[Telegram Bot]
```

## 🛠 Component Details

### 1. Crawler Engine (`crawler.py`)
- **Library**: `httpx` for async requests.
- **Pattern Matching**: Detects ATS based on URL (e.g., `boards.greenhouse.io`, `jobs.lever.co`).
- **Keyword Logic**: RegEx for "Data Engineer" and "Analytics Engineer" in titles and descriptions.

### 2. Storage Layer (`storage.py`)
- **Technology**: SQLite.
- **Schema**:
    - `jobs` (id: PK, company: str, title: str, link: str, hash: str, notified: bool, created_at: timestamp)
- **Hash Logic**: `SHA256(company + link)` to uniquely identify job postings regardless of title variations.

### 3. Telegram Link
- Integrates with `team/.env` credentials.
- Retries on 429 (Rate Limit) responses using exponential backoff.

## 🚀 Scalability & Resilience
- **Randomized Jitter**: Crawls include a random sleep (10-30s) between companies to avoid WAF (Web Application Firewall) triggers.
- **Stateless Crawling**: Each run is independent, syncing state from SQLite before starting.

## ⚠️ Known Constraints
- **Workday**: Hard to scrape without a browser. Phase 1 will focus on API-driven ATS (Greenhouse/Lever) which cover 80% of target startups.
