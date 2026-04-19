# ADR-001: Job Crawler Architecture for Project Watchtower

**Status:** Accepted
**Date:** 2026-04-18
**Deciders:** Satya (Backend), Adam (PM), User (Manager)

## Context
The user needs an autonomous system to monitor 10-20 company career pages for "Data Engineer" and "Analytics Engineer" roles. The system must notify via Telegram and avoid duplicate alerts. The user already has a local Ollama instance and an established Telegram bot.

## Decision
We chose a **Distributed Polling Architecture** with **SQLite Persistence**. The system is built in Python and leverages the public JSON APIs of major ATS platforms (Greenhouse/Lever) to ensure high reliability and low latency.

## Options Considered

### Option A: API-Driven Polling (Selected)
Using Greenhouse/Lever public APIs to fetch job data.
| Dimension | Assessment |
|-----------|------------|
| Complexity | Low |
| Cost | Zero (Free APIs) |
| Scalability | High (Fast, low-bandwidth) |
| Team familiarity | High |

**Pros:**
- Extremely reliable (no HTML parsing issues).
- Fast execution.
- Low risk of IP blocking.

**Cons:**
- Limited to companies using these specific ATS platforms.

### Option B: Headless Browser Scraping (Playwright)
Using a full browser to render career pages.
| Dimension | Assessment |
|-----------|------------|
| Complexity | High |
| Cost | High (Resource intensive) |
| Scalability | Low |
| Team familiarity | Medium |

**Pros:**
- Can scrape any website (Workday, Oracle, Custom).

**Cons:**
- Heavy memory/CPU footprint.
- High maintenance (site changes break scrapers).

## Trade-off Analysis
We prioritized **Speed and Reliability** for the first phase. By focusing on Greenhouse and Lever APIs, we cover 80% of the target "frontier" AI companies with minimal resource usage. Option B is reserved for future expansion into Workday-based legacy sites.

## Consequences
- **Easier**: Fast development and zero-maintenance for supported sites.
- **Harder**: Adding custom-built career sites will require new BS4/Playwright logic.
- **Revisit**: We'll need to revisit this once the target list expands beyond 20 companies to ensure we stay under rate limits.

## Action Items
1. [x] Implement Greenhouse/Lever API scrapers.
2. [x] Setup SQLite persistence.
3. [x] Integrate with Agent Fleet Telegram bot.
