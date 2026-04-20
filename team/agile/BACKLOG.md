# Agile Backlog

This file tracks all requirements, feature requests, and bugs. Items move from here to the Kanban board for execution.

| ID | Title | Priority | Status | Assigned | Role |
|---|---|---|---|---|---|
| REQ-001 | Initialize Team Personas | High | Completed | - | All |
| REQ-002 | Setup Agile Infrastructure | High | In Progress | PM | PM |
| REQ-003 | Configure Telegram Integration | High | Completed | - | PM |
| REQ-004 | Implement Fleet Orchestrator | High | Completed | - | Backend |
| REQ-005 | Verify Team Collaboration | Medium | Completed | - | QA |
| **BUG-001** | `is_match()` return type consistency | High | Backlog | - | Backend |
| **BUG-002** | `system.md` persona creation | High | Backlog | - | PM |
| **BUG-003** | Explicit routing in `handle_intel`/`pulse` | High | Backlog | - | Backend |
| **UX-001** | Remove double confirmation in `/add` | Medium | Backlog | - | PM |
| **DOC-001** | Move `datetime` import to module top | Low | Backlog | - | Backend |
| **DOC-002** | Fix "Fount" typo in job summary | Low | Backlog | - | PM |
| **REL-001** | Thread-safe `ContextManager` (Locking) | High | Backlog | - | Backend |
| **FEAT-001** | Enable Ashby targets in `run_all` | Medium | Backlog | - | Backend |
| **PERF-001** | Remove redundant wiki rebuilds | Medium | Backlog | - | Frontend |
| **MAINT-001** | Remove orphaned `last_update_id` code | Low | Backlog | - | Backend |
| **MAINT-002** | Replace bare `except:` clauses | Low | Backlog | - | Backend |
| **DATA-001** | Add `discovered_at` to DB schema | Medium | Backlog | - | Backend |
| **DOC-003** | Update `ONBOARDING.md` for dual-bot | Medium | Backlog | - | PM |
| **ARCH-001** | Modularize `fleet_orchestrator.py` | High | Backlog | - | Backend |
| **OPS-001** | Implement structured `logging` | Medium | Backlog | - | Backend |
| **OPS-002** | Add signal-based graceful shutdown | Medium | Backlog | - | Backend |
| **SEC-002** | Implement input sanitization | High | Backlog | - | Backend |
| **PERF-002** | Implement `requests.Session()` pooling | Medium | Backlog | - | Backend |
| **OPS-003** | Add Ollama rate limiting (semaphore) | Medium | Backlog | - | Backend |
| **SEC-001** | Secure `.env` permissions (chmod 600) | High | Backlog | - | PM |

| **INT-001** | Add new fields to `jobs.db` scheme + store full JDs in crawler | High | Backlog | - | Backend |
| **INT-002** | Create `profile` directory and implement `preferences.yaml` | High | Backlog | - | Backend |
| **INT-003** | Port ATS Scoring Logic (SKILLS.md) to Python + Ollama | High | Backlog | - | Backend |
| **INT-004** | Implememt `/score`, `/apply`, and `/track` bot commands | High | Backlog | - | Backend |
| **INT-005** | Port `resume_builder_v2.js` DOCX to `python-docx` | Medium | Backlog | - | Backend |
| **INT-006** | Implement company framing/tailoring engine | Medium | Backlog | - | Backend |
| **INT-007** | Implement `/followups` automation | Low | Backlog | - | PM |

## Future Ideas / Icebox
- [ ] Integration with Jira/Notion.
- [ ] Performance monitoring dashboard.
- [ ] Multi-agent "War Room" mode for rapid debugging.
