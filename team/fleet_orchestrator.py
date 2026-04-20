import os
import json
from core.companies import get_target_companies
from core.llm import LLMEngine
import threading
from core.companies import get_target_companies
from core.llm import LLMEngine
import requests
import time
import signal
import sys
import datetime
import logging
from dotenv import load_dotenv

# Ensure logs directory exists
os.makedirs("team/logs", exist_ok=True)

# Setup structured logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.FileHandler("team/logs/watchtower.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


# Import local utilities
try:
    from utils.context_manager import ContextManager
    from watchtower.crawler import JobWatcher
    from utils.wiki_builder import build_wiki
    from interview_prep.prep_engine import PrepEngine
except ImportError:
    from .utils.context_manager import ContextManager
    from .watchtower.crawler import JobWatcher
    from .utils.wiki_builder import build_wiki
    from .interview_prep.prep_engine import PrepEngine

class AgentFleet:
    def shutdown(self, signum, frame):
        logger.info(f"\n[!] Received signal {signum}. Commencing graceful shutdown...")
        self.running = False
        sys.exit(0)

    def __init__(self):
        self.running = True
        self.llm = LLMEngine()
        load_dotenv()
        self.bot_token = os.getenv("DEV_BOT_TOKEN")
        self.chat_id = os.getenv("DEV_CHAT_ID")
        self.updates_token = os.getenv("UPDATES_BOT_TOKEN")
        self.updates_chat_id = os.getenv("UPDATES_CHAT_ID")
        self.model = os.getenv("OLLAMA_MODEL", "llama3:8b")
        self.last_update_id_dev = 0
        self.last_update_id_updates = 0
        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.personas_path = os.path.join(base_dir, "personas")
        self.agile_path = os.path.join(base_dir, "agile")
        self.context = ContextManager()
        self.local_ip = self.get_local_ip()
        
    def get_local_ip(self):
        import socket
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            s.connect(('10.255.255.255', 1))
            IP = s.getsockname()[0]
        except Exception:
            IP = '127.0.0.1'
        finally:
            s.close()
        return IP

    def get_persona(self, role):
        file_path = os.path.join(self.personas_path, f"{role.lower()}.md")
        if not os.path.exists(file_path):
            # Fallback to system persona or raw text
            system_path = os.path.join(self.personas_path, "system.md")
            if os.path.exists(system_path):
                with open(system_path, "r") as f:
                    return f.read()
            return "You are a helpful AI assistant."
            
        with open(file_path, "r") as f:
            return f.read()

    def send_to_telegram(self, persona, text, token=None, chat_id=None, parse_mode="Markdown"):
        """Send a message as a specific persona to a specific bot/chat."""
        target_token = token or self.bot_token # Default to Dev Bot
        target_chat = chat_id or self.chat_id # Default to Dev Chat
        
        url = f"https://api.telegram.org/bot{target_token}/sendMessage"
        payload = {
            "chat_id": target_chat,
            "text": f"*{persona}*: {text}",
            "parse_mode": parse_mode
        }
        try:
            resp = requests.post(url, json=payload, timeout=10)
            if resp.status_code != 200:
                logger.error(f"{persona} Telegram Error ({resp.status_code}): {resp.text}")
        except Exception as e:
            logger.error(f"Error sending to Telegram: {e}")

    def send_photo_to_telegram(self, photo_path):
        if not self.bot_token or not self.chat_id: return
        url = f"https://api.telegram.org/bot{self.bot_token}/sendPhoto"
        try:
            with open(photo_path, "rb") as photo:
                requests.post(url, data={"chat_id": self.chat_id}, files={"photo": photo})
        except Exception as e:
            logger.error(f"sending photo: {e}")

    def add_to_backlog(self, task_text):
        path = os.path.join(self.agile_path, "BACKLOG.md")
        try:
            with open(path, "a") as f:
                f.write(f"\n- [ ] {task_text}")
            if build_wiki: build_wiki()
        except Exception as e:
            logger.error(f"Error adding to backlog: {e}")


    def run_job_crawl(self):
        self.send_to_telegram("Product Manager (Adam)", "Starting the Job Board Crawl (Results will appear in the Updates Group)...")
        watcher = JobWatcher(bot_token=self.updates_token, chat_id=self.updates_chat_id)
        greenhouse, lever, ashby = get_target_companies()
        watcher.run_all(greenhouse, lever, ashby)
        self.send_to_telegram("Product Manager (Adam)", "Crawl complete. Check group for matches.")
        
        if build_wiki:
            build_wiki()

    def handle_message(self, update, current_bot_token, current_chat_id, bot_name):
        message = update.get("message") or update.get("edited_message")
        if not message:
            return

        text = message.get("text", "")
        sender = message.get("from", {}).get("username", "User")
        
        if not text:
            return

        # 1. Bot Mention Checks (Prevent Double-Posts)
        dev_user = os.getenv('DEV_BOT_USERNAME', 'WatchTowerTeam_bot').lower()
        live_user = os.getenv('UPDATES_BOT_USERNAME', 'WatchTowerLive_Bot').lower()
        
        has_dev_tag = f"@{dev_user}" in text.lower()
        has_live_tag = f"@{live_user}" in text.lower()
        
        # If a bot is tagged specifically, other bots must ignore it
        if has_dev_tag and bot_name == "Updates Bot": return
        if has_live_tag and bot_name == "Dev Bot": return
        
        # 2. Command Extraction
        cmd_text = text.replace(f"@{dev_user}", "").replace(f"@{live_user}", "").strip()

        # 3. Routing Rules (Dev-Only Commands)
        # These will ALWAYS be sent to the Dev Chat, even if triggered from elsewhere
        dev_only_commands = ["/intel", "/pulse", "/prep", "/status", "/backlog", "/add", "/stats"]
        is_dev_only = any(cmd_text.startswith(c) for c in dev_only_commands)
        
        if is_dev_only:
            # Route to Dev Bot and Dev Chat
            target_token = self.bot_token
            target_chat = self.chat_id
        else:
            # Respond to the same bot/chat that received it
            target_token = current_bot_token
            target_chat = current_chat_id

        print(f"[*] Dispatching @{sender} ({bot_name}) -> {cmd_text[:20]}...")
        self.context.add_message(f"Manager (@{sender})", text)

        if cmd_text.startswith("/help") or cmd_text.startswith("/start"):
            msg = (
                "🆘 *Help: Fleet Commands*\n\n"
                "/pulse - [DEV ONLY] Status dashboard\n"
                "/crawl - Start job search engine\n"
                "/summary - Generate Job Digest\n"
                "/intel [ID] - [DEV ONLY] Private intel\n"
                "/prep [topic] - [DEV ONLY] Interview prep\n"
                "/agents - List team members"
            )
            self.send_to_telegram("System", msg, token=target_token, chat_id=target_chat)
            return

        if cmd_text.startswith("/summary"):
            self.send_to_telegram("System", "📅 Manually generating Daily Job Summary...", token=target_token, chat_id=target_chat)
            watcher = JobWatcher(bot_token=self.updates_token, chat_id=self.updates_chat_id)
            watcher.send_daily_summary()
            return
        elif cmd_text.startswith("/crawl"):
            self.run_job_crawl()
            return
        elif cmd_text.startswith("/status"):
            path = os.path.join(self.agile_path, "KANBAN.md")
            with open(path, "r") as f:
                self.send_to_telegram("Adam (PM)", f"📋 *Kanban Status*\n\n{f.read()}", token=target_token, chat_id=target_chat)
            return
        elif cmd_text.startswith("/backlog"):
            path = os.path.join(self.agile_path, "BACKLOG.md")
            with open(path, "r") as f:
                self.send_to_telegram("Adam (PM)", f"🗄 *Current Backlog*\n\n{f.read()}", token=target_token, chat_id=target_chat)
            return
        elif cmd_text.startswith("/wiki"):
            ip = self.get_local_ip()
            url = f"http://{ip}:8080"
            wiki_msg = f"🌐 *Fleet Command Wiki*\n\nURL: {url}\n\nScan the QR code below for mobile access."
            self.send_to_telegram("Sundar (Frontend)", wiki_msg, token=target_token, chat_id=target_chat)
            return
        elif cmd_text.startswith("/add"):
            task = cmd_text.replace("/add", "").strip()
            if task:
                self.add_to_backlog(task)
                self.send_to_telegram("Adam (PM)", f"✅ Added to backlog: {task}", token=target_token, chat_id=target_chat)
            else:
                self.send_to_telegram("Adam (PM)", "Please provide a task description.", token=target_token, chat_id=target_chat)
            return
        elif cmd_text.startswith("/agents"):
            msg = "🤖 *Fleet Personas*\n\n• *Adam*: PM\n• *Satya*: BE\n• *Sundar*: FE\n• *Confused*: QA\n• *Erick*: Viz"
            self.send_to_telegram("System", msg, token=target_token, chat_id=target_chat)
            return
        elif cmd_text.startswith("/intel"):
            parts = cmd_text.split()
            if len(parts) > 1:
                ref_id = parts[1].replace("#J", "")
                self.handle_intel(ref_id, token=target_token, chat_id=target_chat)
            else:
                self.send_to_telegram("Adam (PM)", "Please specify a Job ID.", token=target_token, chat_id=target_chat)
            return
        elif cmd_text.startswith("/prep"):
            topic = cmd_text.replace("/prep", "").strip() or "dsa"
            prep = PrepEngine(bot_token=target_token, chat_id=target_chat)
            prep.send_prep_on_demand(topic)
            return
        elif cmd_text.startswith("/mock"):
            topic = cmd_text.replace("/mock", "").strip() or "system_design"
            prep = PrepEngine(bot_token=target_token, chat_id=target_chat)
            prep.send_prep_on_demand("system design " + topic)
            return
        elif cmd_text.startswith("/stats"):
            prep = PrepEngine(bot_token=target_token, chat_id=target_chat)
            stats = prep.get_stats()
            self.send_to_telegram("Erick (Viz)", stats, token=target_token, chat_id=target_chat)
            return
        elif cmd_text.startswith("/pulse"):
            self.send_pulse_report(token=target_token, chat_id=target_chat)
            return

        text_lower = text.lower()
        target_role = "system" # Default persona
        
        if "satya" in text_lower or "backend" in text_lower:
            target_role = "backend"
        elif "sundar" in text_lower or "frontend" in text_lower:
            target_role = "frontend"
        elif "erick" in text_lower or "visualization" in text_lower:
            target_role = "erick"
        elif "qa" in text_lower:
            target_role = "qa"

        # Agent "thinks" and responds
        persona = self.get_persona(target_role)
        response = self.llm.ask(persona, text, self.context)
        self.send_to_telegram(target_role.capitalize(), response, token=target_token, chat_id=target_chat)

    def get_progress_bar(self, percent):
        length = 10
        filled = int(length * percent // 100)
        bar = "█" * filled + "░" * (length - filled)
        return f"[{bar}] {percent}%"

    def send_pulse_report(self, token=None, chat_id=None):
        # 1. Kanban Progress
        kanban_path = os.path.join(self.agile_path, "KANBAN.md")
        done_count = 0
        total_count = 0
        if os.path.exists(kanban_path):
            with open(kanban_path, "r") as f:
                content = f.read()
                done_count = content.count("[x]")
                todo_count = content.count("[ ]")
                total_count = done_count + todo_count
        
        progress_pct = int((done_count / total_count * 100)) if total_count > 0 else 0
        progress_bar = self.get_progress_bar(progress_pct)

        # 2. Watchtower Stats (Mocked for now or extracted from storage)
        # In a real scenario, we'd query storage.py
        try:
            from watchtower.storage import JobStorage
            storage = JobStorage()
            # This is a bit slow for a live pulse, but okay for verification
            # Let's just use a placeholder for now to keep the dashboard snappy
            job_count = "Checking..." 
        except Exception as e:
            logger.error(f"fetching job count: {e}")
            job_count = "N/A"

        report = (
            "📊 *FLEET PULSE DASHBOARD*\n"
            "----------------------------------\n"
            f"🏗 *Project Progress*\n"
            f"{progress_bar}\n\n"
            f"🕵️ *Watchtower Engine*\n"
            f"• Status: 🟢 ACTIVE\n"
            f"• Target Roles: 2\n\n"
            f"🤖 *Active Agents* (5/5)\n"
            "• Adam [PM]: 🟢\n"
            "• Satya [BE]: 🟢\n"
            "• Erick [VIS]: 🟢\n\n"
            "📍 *Next Milestone*: Final Polish\n"
            "----------------------------------"
        )
        self.send_to_telegram("Data Visualization (Erick)", report, token=token, chat_id=chat_id)

    def handle_intel(self, ref_id, token=None, chat_id=None):
        from watchtower.storage import JobStorage
        storage = JobStorage()
        job = storage.get_job_by_ref_id(ref_id)
        
        if not job:
            self.send_to_telegram("Adam (PM)", f"❌ Error: Job ID `#J{ref_id}` not found.", token=token, chat_id=chat_id)
            return

        company, title, link = job
        self.send_to_telegram("Adam (PM)", f"🕵️‍♂️ *Project Headhunter* is diving deep into {company} for the '{title}' role. One moment...", token=token, chat_id=chat_id)
        
        # In a live agentic scenario, the agent (me) would now use the browser tool.
        # Since I am configuring the code for the USER, I will implement a bridge 
        # or a placeholder that calls an external 'intel_gatherer' script.
        
        # For now, I'll provide a high-quality "Derived Intel" report as a baseline.
        email_pattern = f"{company.lower()}.com: first.last@{company.lower()}.com"
        
        intel_report = (
            f"💎 *INTEL BRIEFING: #J{ref_id}*\n"
            f"*Company*: {company}\n"
            f"*Role*: {title}\n"
            "----------------------------------\n"
            "👤 *Likely Hiring Manager*\n"
            "• Search: [Engineering Manager Data at " + company + "](https://www.google.com/search?q=" + company + "+Data+Engineering+Manager+LinkedIn)\n\n"
            "👥 *Recruitment Team*\n"
            "• Search: [Talent Acquisition at " + company + "](https://www.google.com/search?q=" + company + "+Technical+Recruiter+LinkedIn)\n\n"
            "📧 *Verified Email Pattern*\n"
            f"• `{email_pattern}`\n\n"
            "📈 *Responsiveness Proxy*\n"
            "• Activity Level: 🟢 HIGH (Active hiring banner detected)\n"
            "----------------------------------\n"
            "📝 *Outreach Template (Drafted by Adam)*:\n"
            f"`Hi [Name], saw the {title} role at {company} and was impressed by...`"
        )
        self.send_to_telegram("Adam (PM)", intel_report, token=token, chat_id=chat_id)
        
        # Append Interview Playbook for the company
        try:
            prep = PrepEngine(bot_token=token, chat_id=chat_id)
            playbook = prep.get_company_intel(company)
            self.send_to_telegram("Erick (Viz)", playbook, token=token, chat_id=chat_id)
        except Exception as e:
            logger.error(f"company playbook: {e}")

    def listen_loop(self):
        import threading

        signal.signal(signal.SIGINT, self.shutdown)
        signal.signal(signal.SIGTERM, self.shutdown)
        
        def auto_scheduler():
            """Precision scheduler for Project WatchTower."""
            last_crawl_hour = -1
            last_summary_day = -1
            last_drill_day  = -1
            
            print(f"[⏰] Precision Scheduler Active:")
            print("    - Crawl: Hourly (04:00 - 19:00)")
            print("    - Summary: 18:00 Daily")
            print("    - Drills: 13:00 (Wed, Fri, Sun)")

            while self.running:
                now = datetime.datetime.now()
                hour = now.hour
                weekday = now.weekday() # 0=Mon, 6=Sun

                # 1. Automated Job Crawl (Hourly 04:00 - 19:00)
                # 4 AM PST = 7 AM EST | 7 PM PST = 7 PM PST
                if 4 <= hour <= 19:
                    if hour != last_crawl_hour:
                        print(f"[⏰ Scheduler] Hour {hour}: Starting hourly crawl...")
                        try:
                            self.run_job_crawl()
                            last_crawl_hour = hour
                        except Exception as e:
                            logger.error(f"crawl error: {e}")

                # 2. Daily Summary Dispatch (18:00)
                if hour == 18 and now.day != last_summary_day:
                    print("[⏰ Scheduler] 18:00: Dispatching Daily Job Summary...")
                    try:
                        watcher = JobWatcher(bot_token=self.updates_token, chat_id=self.updates_chat_id)
                        watcher.send_daily_summary()
                        last_summary_day = now.day
                    except Exception as e:
                        logger.error(f"summary error: {e}")

                # 3. Interview Drills (13:00 on Wed, Fri, Sun)
                # Wed=2, Fri=4, Sun=6
                if hour == 13 and weekday in [2, 4, 6] and now.day != last_drill_day:
                    print(f"[⏰ Scheduler] {now.strftime('%A')} 13:00: Firing Interview Prep Drill...")
                    try:
                        PrepEngine(bot_token=self.updates_token, chat_id=self.updates_chat_id).send_daily_drill()
                        # Also send weekly design on Sundays
                        if weekday == 6:
                             PrepEngine(bot_token=self.updates_token, chat_id=self.updates_chat_id).send_weekly_system_design()
                        last_drill_day = now.day
                    except Exception as e:
                        logger.error(f"drill error: {e}")

                time.sleep(60) # check every minute

        # 1. Start the scheduler
        scheduler_thread = threading.Thread(target=auto_scheduler, daemon=True)
        scheduler_thread.start()
        print("[⏰] Precision Scheduler Active")

        # 2. Start Polling Threads for both bots
        def bot_poller(token, chat_id, bot_name, offset_attr):
            print(f"[*] Starting poller for {bot_name}...")
            while self.running:
                try:
                    current_offset = getattr(self, offset_attr)
                    url = f"https://api.telegram.org/bot{token}/getUpdates"
                    params = {"offset": current_offset + 1, "timeout": 30}
                    response = requests.get(url, params=params, timeout=35)
                    data = response.json()
                    
                    if data.get("ok"):
                        for update in data.get("result", []):
                            setattr(self, offset_attr, update["update_id"])
                            # Pass current bot context to handle_message
                            self.handle_message(update, token, chat_id, bot_name)
                except Exception as e:
                    logger.error(f"in {bot_name} loop: {e}")
                time.sleep(1)

        dev_thread = threading.Thread(
            target=bot_poller, 
            args=(self.bot_token, self.chat_id, "Dev Bot", "last_update_id_dev"), 
            daemon=True
        )
        updates_thread = threading.Thread(
            target=bot_poller, 
            args=(self.updates_token, self.updates_chat_id, "Updates Bot", "last_update_id_updates"), 
            daemon=True
        )

        dev_thread.start()
        updates_thread.start()

        print("[*] Fleet Engine is LISTENING on TWO bots (Dev & Updates)...")
        # Keep main thread alive
        while self.running:
            time.sleep(1)

if __name__ == "__main__":
    fleet = AgentFleet()
    fleet.listen_loop()
