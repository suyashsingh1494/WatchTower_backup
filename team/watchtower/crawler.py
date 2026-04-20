import requests
import json
import time
import os
import logging
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

# Use our existing storage layer
try:
    from .storage import JobStorage
except ImportError:
    from storage import JobStorage

class JobWatcher:
    def __init__(self, bot_token=None, chat_id=None):
        load_dotenv()
        self.bot_token = bot_token or os.getenv("UPDATES_BOT_TOKEN")
        self.chat_id = chat_id or os.getenv("UPDATES_CHAT_ID")
        self.storage = JobStorage()
        self.target_roles = [
            "Data Engineer",
            "Analytics Engineer",
            # "Machine Learning Engineer",
            "Data Platform Engineer",
            # "MLOps Engineer",
            # "ML Engineer",
        ]
        
    def send_telegram(self, company, title, link, is_elite=False, ref_id=None):
        if not self.bot_token or not self.chat_id:
            logger.warning(f"Telegram: {company} - {title}")
            return
            
        emoji = "💎" if is_elite else "🚨"
        tag = " *[ELITE]* " if is_elite else ""
        ref_tag = f"`#J{ref_id}` " if ref_id else ""
        
        text = f"{ref_tag}{emoji} *NEW JOB POSTED*{tag}\n\n*Company*: {company}\n*Title*: {title}\n\n[View Job]({link})"
        url = f"https://api.telegram.org/bot{self.bot_token}/sendMessage"
        payload = {
            "chat_id": self.chat_id,
            "text": text,
            "parse_mode": "Markdown"
        }
        try:
            resp = self.session.post(url, json=payload)
            if resp.status_code != 200:
                logger.warning(f"Telegram API Error ({resp.status_code}): {resp.text}")
            time.sleep(1) # Rate limit protection
        except Exception as e:
            logger.error(f"to send telegram: {e}")

    def crawl_greenhouse(self, company_id):
        # Greenhouse has a public JSON API: boards.greenhouse.io/v1/boards/<id>/jobs
        logger.info(f"Crawling Greenhouse: {company_id}")
        url = f"https://boards-api.greenhouse.io/v1/boards/{company_id}/jobs"
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            jobs = response.json().get("jobs", [])
            for job in jobs:
                title = job.get("title")
                link = job.get("absolute_url")
                match_result = self.is_match(title)
                if match_result[0]: # is_match
                    self.process_found_job(company_id.capitalize(), title, link, match_result)
        except Exception as e:
            logger.warning(f"Error crawling {company_id}: {e}")

    def crawl_lever(self, company_id):
        # Lever has a public JSON API: api.lever.co/v0/postings/<id>
        logger.info(f"Crawling Lever: {company_id}")
        url = f"https://api.lever.co/v0/postings/{company_id}"
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            postings = response.json()
            for post in postings:
                title = post.get("text")
                link = post.get("hostedUrl")
                match_result = self.is_match(title)
                if match_result[0]: # is_match
                    self.process_found_job(company_id.capitalize(), title, link, match_result)
        except Exception as e:
            logger.warning(f"Error crawling {company_id}: {e}")

    def crawl_ashby(self, company_id, display_name=None):
        # Ashby is a rising ATS with a clean JSON API
        logger.info(f"Crawling Ashby: {company_id}")
        url = f"https://jobs.ashbyhq.com/api/non-user-facing/job-board/by-handle?handle={company_id}"
        name = display_name or company_id.capitalize()
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            jobs = data.get("jobPostings", [])
            for job in jobs:
                title = job.get("title", "")
                job_id = job.get("id", "")
                link = f"https://jobs.ashbyhq.com/{company_id}/{job_id}"
                match_result = self.is_match(title)
                if match_result[0]: # is_match
                    self.process_found_job(name, title, link, match_result)
        except Exception as e:
            logger.warning(f"Error crawling Ashby {company_id}: {e}")

    def is_match(self, title):
        title_lower = title.lower()
        
        # 1. Mandatory Exclusions (Noise Reduction)
        exclusions = ["intern", "junior", "associate", "entry", "internship"]
        if any(x in title_lower for x in exclusions):
            return False, False

        # Role Matching
        match = False
        for role in self.target_roles:
            if role.lower() in title_lower:
                match = True
                break
        
        if not match: 
            return False, False

        # 3. Elite Role Detection
        elite_keywords = ["staff", "senior", "principal", "lead", "architect", "head"]
        is_elite = any(x in title_lower for x in elite_keywords)
        
        return True, is_elite

    def process_found_job(self, company, title, link, match_result=None):
        if match_result is None:
            match_result = self.is_match(title)
        
        is_match, is_elite = match_result
        if not is_match: return
        
        ref_id = self.storage.add_job(company, title, link)
        if ref_id:
            logger.info(f"NEW MATCH (Saved to DB): {company} - {title} (ID: {ref_id}, Elite: {is_elite})")
            # Immediate notifications disabled per "Daily Summary" requirement

    def run_all(self, greenhouse_targets, lever_targets, ashby_targets=None):
        for target in greenhouse_targets:
            self.crawl_greenhouse(target)
        for target in lever_targets:
            self.crawl_lever(target)
        if ashby_targets:
            for target in ashby_targets:
                if isinstance(target, tuple):
                    self.crawl_ashby(target[0], target[1])
                else:
                    self.crawl_ashby(target)
        
        self.send_daily_summary()

    def send_daily_summary(self):
        unnotified = self.storage.get_unnotified_jobs()
        if not unnotified:
            logger.info(f"No new jobs to summarize today.")
            return

        logger.info(f"Preparing daily summary for {len(unnotified)} jobs...")
        
        summary_lines = [
            "📅 *DAILY JOB DIGEST*",
            f"Found {len(unnotified)} new opportunities today:",
            ""
        ]
        
        ref_ids = []
        for ref_id, company, title, link in unnotified:
            # Detect elite status for summary formatting
            elite_keywords = ["staff", "senior", "principal", "lead", "architect", "head"]
            is_elite = any(x in title.lower() for x in elite_keywords)
            prefix = "💎" if is_elite else "📍"
            
            summary_lines.append(f"{prefix} *{company}*")
            summary_lines.append(f"└ {title}")
            summary_lines.append(f"└ [Apply Here]({link})")
            summary_lines.append("")
            ref_ids.append(ref_id)

        full_message = "\n".join(summary_lines)
        
        # Safe Truncation for Telegram (approx 4096 limit)
        if len(full_message) > 4000:
            logger.warning(f"Summary too long, truncating safely...")
            # Find the last complete job entry to avoid breaking Markdown entities
            safe_cutoff = full_message.rfind("💎", 0, 3900)
            if safe_cutoff == -1:
                safe_cutoff = full_message.rfind("📍", 0, 3900)
            
            if safe_cutoff != -1:
                full_message = full_message[:safe_cutoff] + "\n\n... (and more, check your dashboard)"
            else:
                full_message = full_message[:3900] + "\n\n... (and more, check your dashboard)"

        # Use the existing bot client if possible, otherwise use env
        url = f"https://api.telegram.org/bot{self.bot_token}/sendMessage"
        payload = {
            "chat_id": self.chat_id,
            "text": full_message,
            "parse_mode": "Markdown",
            "disable_web_page_preview": True
        }
        
        try:
            resp = self.session.post(url, json=payload)
            if resp.status_code == 200:
                self.storage.mark_as_notified(ref_ids)
                logger.info(f"Daily summary sent successfully.")
            else:
                logger.warning(f"summary failed: {resp.text}")
        except Exception as e:
            logger.error(f"sending summary: {e}")

if __name__ == "__main__":
    watcher = JobWatcher()
    
    # Initial seed list based on common Tech companies
    greenhouse = ["openai", "figma", "doorDash", "notion", "databricks", "zoox"]
    lever = ["netflix", "nvidia", "superhuman", "zocdoc"]
    
    watcher.run_all(greenhouse, lever)
