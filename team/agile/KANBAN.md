## 📋 To Do
- [ ] **ARCH-001**: Modularize `fleet_orchestrator.py`
- [ ] **OPS-001**: Implement structured `logging`
- [ ] **OPS-002**: Add signal-based graceful shutdown
- [ ] **SEC-002**: Implement input sanitization
- [ ] **PERF-002**: Implement `requests.Session()` pooling
- [ ] **OPS-003**: Add Ollama rate limiting (semaphore)

## 🚧 In Progress
*None*

## 🧐 Review
*None*

## ✅ Done
- [x] **REL-001**: Thread-safe `ContextManager` (Locking)
- [x] **FEAT-001**: Enable Ashby targets in `run_all`
- [x] **PERF-001**: Remove redundant wiki rebuilds
- [x] **MAINT-001**: Remove orphaned `last_update_id` code
- [x] **MAINT-002**: Fix bare `except` usage
- [x] **DATA-001**: Add `discovered_at` to DB schema
- [x] **DOC-003**: Update `ONBOARDING.md`
- [x] **BUG-001**: `is_match()` return type consistency
- [x] **BUG-002**: `system.md` persona creation
- [x] **BUG-003**: Explicit routing in `handle_intel`/`pulse`
- [x] **UX-001**: Remove double confirmation in `/add`
- [x] **DOC-001**: Move `datetime` import to top
- [x] **DOC-002**: Fix \"Fount\" typo in summary
- [x] **SEC-001**: Secure `.env` permissions
- [x] Create End-to-End System Design (Full Blueprint)
- [x] Implement Dynamic Templating Engine (build_dashboards.py)
- [x] Centralize Shared CSS (global.css)
- [x] Create directory structure
- [x] Initialize Team Personas (REQ-001)
- [x] Setup Agile Infrastructure (REQ-002)
- [x] Configure Telegram Integration (REQ-003)
- [x] Implement Fleet Orchestrator (REQ-004)
- [x] Verify Team Collaboration (REQ-005)
- [x] Project Watchtower: Requirements & Design (REQ-006)
- [x] Project Watchtower: Crawler & Storage (REQ-007, REQ-008)
- [x] Integrations: Telegram Bidirectional Interaction (REQ-009)
- [x] Add Data Vis Expert: Erick
- [x] **REQ-010**: Job Search Dashboard + Interview Intel Hub built
    - [x] 8-Week Roadmap & Company Intel
    - [x] Compact unified headers across pages
    - [x] Website-styled Telegram CTA redesign
    - [x] Split development page (intel.html) from live jobs (index.html)
    - [x] Point all integrations to new `WatchTowerLive_Bot`
