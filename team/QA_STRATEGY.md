# WatchTower QA Strategy & Testing Manifest

**Owner**: Confused (QA Persona)  
**Objective**: Ensure zero-duplicate communication, 100% data integrity for job postings, and secure routing of confidential intelligence.

---

## 📅 Testing Schedule

### 1. Daily Smoke Test (9:00 AM PST)
*   **Goal**: Verify poller health and primary command responsiveness.
*   **Checklist**:
    - [ ] Type `/pulse` in the Dev Chat. Verify graphical report returns within 3s.
    - [ ] Type `/help` in the Updates Group. Verify response is from `@WatchTowerLive_Bot` only.
    - [ ] Check `logs/` for any "Read Timeout" patterns from Telegram API.

### 2. Job Integrity Audit (Wednesdays & Fridays)
*   **Goal**: Verify crawler accuracy and deduplication logic.
*   **Checklist**:
    - [ ] Run `/crawl` manually.
    - [ ] Query `jobs.db` for duplicates: `SELECT url, COUNT(*) FROM jobs GROUP BY url HAVING COUNT(*) > 1;`
    - [ ] Verify 💎 Elite roles are correctly captured.

### 3. Communication Security Audit (Bi-Weekly)
*   **Goal**: Ensure confidential intel never leaks into the public group.
*   **Checklist**:
    - [ ] Trigger `/intel 1` from the **Public Group**.
    - [ ] **Success Criteria**: The group remains silent; the briefing appears **only** in the Private Dev Chat.
    - [ ] Trigger `/prep sql` from the **Public Group**.
    - [ ] **Success Criteria**: The practice question appears **only** in the Private Dev Chat.

---

## 🛠️ Testing Scenarios (QA Playbook)

| Scenario | Input | Expected Behavior |
| :--- | :--- | :--- |
| **Tagged Interaction** | `@WatchTowerTeam_bot /pulse` | Dev Bot responds. Updates Bot ignores. |
| **Cross-Talk Prevention** | `@WatchTowerLive_Bot /intel 1` | Redirected to Dev Bot / Dev Chat. Group gets no data. |
| **Silent Fail Recovery** | Kill `fleet_orchestrator` | `systemd` restart (if configured) or Manual Restart triggered. |
| **LLM Hammering** | Send 5 messages in 1s | No thread clobbering. Messages processed sequentially. |

---

## 📊 Error Reporting
Any failed test should be logged with:
1. **Timestamp**
2. **Command Used**
3. **Bot Involved**
4. **Error Trace**

> [!IMPORTANT]
> If a "Double Post" is detected, STOP the orchestrator immediately and clear the Telegram message cache by updating the `last_update_id`.
