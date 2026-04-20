# Changelog

All notable changes to the WatchTower project will be documented in this file.

## [2026-04-20] - Phase 3 & Integration Kickoff

### Added
- **PROJECT.md**: High-level system documentation at the root.
- **feature_review.md**: Long-term feature roadmap and priority matrix.
- **implementation_plan.md**: Detailed blueprint for WatchTower × ResumeBuilder integration.
- **ATS Database Fields**: Added `description_text`, `ats_score`, `application_status`, `applied_at`, and `follow_up_date` to `jobs.db`.
- **Integration Backlog**: Added INT-001 through INT-007 to `team/agile/BACKLOG.md`.

### Changed
- **ARCH-001 (Modularization)**: Refactored `fleet_orchestrator.py` monolith. Extracted `LLMEngine` and `companies` list into `team/core/`.
- **OPS-001 (Logging)**: Replaced print statements with structured logging to `team/logs/watchtower.log`.
- **OPS-002 (Graceful Shutdown)**: Implemented SIGINT/SIGTERM handlers for clean exits.
- **OPS-003 (Rate Limiting)**: Added BoundedSemaphore to prevent local Ollama resource exhaustion.
- **PERF-002 (Connection Pooling)**: Implemented `requests.Session()` in `crawler.py` for significant speed improvements.
- **SEC-002 (Input Sanitization)**: Added regex-based sanitization for all incoming Telegram messages.

### Fixed
- **fleet_orchestrator.py**: Fixed critical regressions including missing tokens, broken `shutdown` method, and missing `context_manager` argument in `LLMEngine.ask`.
- **Path Resolution**: Fixed issues where `agile/` and `personas/` paths were not being resolved correctly in the background daemon.
