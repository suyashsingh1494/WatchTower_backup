"""
interview_prep/prep_engine.py
The core engine for Project Cracker — dispatches daily interview prep drills,
on-demand practice questions, and system design challenges via Telegram.
"""

import os
import random
import sqlite3
import datetime
from dotenv import load_dotenv

try:
    from .question_bank import DSA_QUESTIONS, SQL_QUESTIONS, SYSTEM_DESIGN_QUESTIONS, SPARK_QUESTIONS, COMPANY_INTERVIEW_INTEL
except ImportError:
    from question_bank import DSA_QUESTIONS, SQL_QUESTIONS, SYSTEM_DESIGN_QUESTIONS, SPARK_QUESTIONS, COMPANY_INTERVIEW_INTEL

import requests

load_dotenv()


class PrepEngine:
    def __init__(self, bot_token=None, chat_id=None):
        self.bot_token = bot_token or os.getenv("DEV_BOT_TOKEN")
        self.chat_id = chat_id or os.getenv("DEV_CHAT_ID")
        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.db_path = os.path.join(base_dir, "prep_history.db")
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS prep_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    question_id TEXT,
                    topic TEXT,
                    sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def _send(self, message):
        if not self.bot_token or not self.chat_id:
            print(message)
            return
        url = f"https://api.telegram.org/bot{self.bot_token}/sendMessage"
        requests.post(url, json={
            "chat_id": self.chat_id,
            "text": message,
            "parse_mode": "Markdown",
            "disable_web_page_preview": True
        })

    def _mark_sent(self, question_id, topic):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("INSERT INTO prep_history (question_id, topic) VALUES (?, ?)", (question_id, topic))

    def _get_recent_ids(self, days=30):
        cutoff = datetime.datetime.now() - datetime.timedelta(days=days)
        with sqlite3.connect(self.db_path) as conn:
            rows = conn.execute(
                "SELECT question_id FROM prep_history WHERE sent_at > ?", (cutoff,)
            ).fetchall()
        return {r[0] for r in rows}

    def _pick_question(self, pool):
        """Pick a question not recently sent."""
        recent = self._get_recent_ids()
        fresh = [q for q in pool if q["id"] not in recent]
        if not fresh:
            fresh = pool  # cycle through if all exhausted
        return random.choice(fresh)

    def send_daily_drill(self):
        """Send the daily multi-category drill — DSA + SQL + Spark."""
        today = datetime.date.today().strftime("%A, %B %d")

        dsa   = self._pick_question(DSA_QUESTIONS)
        sql   = self._pick_question(SQL_QUESTIONS)
        spark = self._pick_question(SPARK_QUESTIONS)

        msg = (
            f"🎯 *DAILY CRACKER DRILL* — {today}\n"
            "━━━━━━━━━━━━━━━━━━━━\n\n"
            f"*🔵 DSA [{dsa['difficulty']}] — {dsa['topic']}*\n"
            f"*{dsa['title']}*\n"
            f"{dsa['prompt']}\n"
            f"💡 Hint: _{dsa['hint']}_\n"
            f"🏢 Tagged at: {', '.join(dsa['companies'])}\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n\n"
            f"*🟠 SQL [{sql['difficulty']}] — {sql['topic']}*\n"
            f"*{sql['title']}*\n"
            f"{sql['prompt']}\n"
            f"💡 Hint: _{sql['hint']}_\n"
            f"🏢 Tagged at: {', '.join(sql['companies'])}\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n\n"
            f"*⚡ SPARK [{spark['difficulty']}] — {spark['topic']}*\n"
            f"*{spark['title']}*\n"
            f"{spark['prompt']}\n"
            f"💡 Hint: _{spark['hint']}_\n"
            f"🏢 Tagged at: {', '.join(spark['companies'])}\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "_Reply with your solution and I'll log your progress!_"
        )

        self._send(msg)
        self._mark_sent(dsa["id"], "DSA")
        self._mark_sent(sql["id"], "SQL")
        self._mark_sent(spark["id"], "Spark")

    def send_weekly_system_design(self):
        """Send a staff-level weekly system design challenge — fires every Sunday."""
        today = datetime.date.today().strftime("%A, %B %d")
        sd = self._pick_question(SYSTEM_DESIGN_QUESTIONS)

        msg = (
            f"🔴 *WEEKLY SYSTEM DESIGN CHALLENGE* — {today}\n"
            "━━━━━━━━━━━━━━━━━━━━\n\n"
            f"*{sd['title']}*\n"
            f"*Level*: {sd['difficulty']} | *Topic*: {sd['topic']}\n\n"
            f"{sd['prompt']}\n\n"
            "*Key Areas to Cover:*\n"
            + "\n".join(f"  • {p}" for p in sd["key_points"]) +
            f"\n\n🏢 Seen at: {', '.join(sd['companies'])}\n\n"
            "_You have until next Sunday. Post your architecture and I'll give feedback._"
        )

        self._send(msg)
        self._mark_sent(sd["id"], "SysDesign")

    def send_prep_on_demand(self, topic=None):
        """Handle /prep [topic] — DSA / SQL / spark / system_design."""
        topic = (topic or "").lower().strip()

        if "sql" in topic:
            q = self._pick_question(SQL_QUESTIONS)
            category = "SQL"
        elif "design" in topic or "system" in topic:
            q = self._pick_question(SYSTEM_DESIGN_QUESTIONS)
            category = "System Design"
        elif "spark" in topic:
            q = self._pick_question(SPARK_QUESTIONS)
            category = "Spark"
        else:
            q = self._pick_question(DSA_QUESTIONS)
            category = "DSA"

        if category == "System Design":
            msg = (
                f"🔴 *ON-DEMAND SYSTEM DESIGN*\n"
                f"*ID*: `{q['id']}` | *Level*: {q['difficulty']}\n"
                f"*Topic*: {q['topic']}\n\n"
                f"*{q['title']}*\n\n"
                f"{q['prompt']}\n\n"
                f"*Key Points*:\n"
                + "\n".join(f"  • {p}" for p in q["key_points"]) +
                f"\n\n🏢 Seen at: {', '.join(q['companies'])}"
            )
        else:
            msg = (
                f"{'🔵' if category == 'DSA' else '🟠'} *ON-DEMAND {category}*\n"
                f"*ID*: `{q['id']}` | *Difficulty*: {q['difficulty']}\n"
                f"*Topic*: {q['topic']}\n\n"
                f"*{q['title']}*\n\n"
                f"{q['prompt']}\n\n"
                f"💡 *Hint*: _{q['hint']}_\n\n"
                f"🏢 Seen at: {', '.join(q['companies'])}"
            )
            if "followup" in q:
                msg += f"\n\n🔁 *Follow-up*: _{q['followup']}_"

        self._send(msg)
        self._mark_sent(q["id"], category)

    def get_company_intel(self, company_name):
        """Return a formatted company-specific interview briefing string."""
        key = company_name.lower().strip()
        intel = COMPANY_INTERVIEW_INTEL.get(key, COMPANY_INTERVIEW_INTEL["default"])

        return (
            f"\n🎓 *INTERVIEW PLAYBOOK*\n"
            f"*Rounds*: {intel['rounds']}\n"
            f"*Key Topics*: {', '.join(intel['focus'])}\n"
            f"*Style*: _{intel['style']}_\n"
            f"💬 *Field Intel*: _{intel['glassdoor_tip']}_\n"
            f"\n💰 *ESTIMATED TOTAL COMP*\n"
            f"• *Senior (L5/E5)*: {intel.get('senior_comp', 'N/A')}\n"
            f"• *Staff (L6/E6)*: {intel.get('staff_comp', 'N/A')}"
        )

    def get_stats(self):
        """Return a detailed prep coverage report with gap analysis."""
        with sqlite3.connect(self.db_path) as conn:
            total = conn.execute("SELECT COUNT(*) FROM prep_history").fetchone()[0]
            topics = conn.execute(
                "SELECT topic, COUNT(*) FROM prep_history GROUP BY topic"
            ).fetchall()

        covered = {t[0]: t[1] for t in topics}
        all_categories = {
            "DSA": len(DSA_QUESTIONS),
            "SQL": len(SQL_QUESTIONS),
            "Spark": len(SPARK_QUESTIONS),
            "SysDesign": len(SYSTEM_DESIGN_QUESTIONS),
        }

        lines = [f"📚 *PREP COVERAGE REPORT* | {total} total sessions\n"]
        for cat, total_q in all_categories.items():
            done = covered.get(cat, 0)
            pct = int(done / total_q * 100) if total_q else 0
            bar_filled = int(pct / 10)
            bar = "█" * bar_filled + "░" * (10 - bar_filled)
            status = "🟢" if pct >= 60 else "🟡" if pct >= 30 else "🔴"
            lines.append(f"{status} *{cat}*: [{bar}] {pct}% ({done}/{total_q})")

        # Gap analysis
        gaps = [cat for cat, total_q in all_categories.items() if covered.get(cat, 0) == 0]
        if gaps:
            lines.append(f"\n⚠️ *Gaps Detected*: {', '.join(gaps)} — no sessions yet!")
            lines.append("_Tip: Use /prep spark or /prep sql to fill the gaps._")
        else:
            lines.append("\n✅ All categories have been practiced — great consistency!")

        return "\n".join(lines)


if __name__ == "__main__":
    engine = PrepEngine()
    engine.send_daily_drill()
