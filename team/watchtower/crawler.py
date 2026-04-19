import requests
import json
import time
import os
from dotenv import load_dotenv

# Use our existing storage layer
try:
    from .storage import JobStorage
except ImportError:
    from storage import JobStorage

class JobWatcher:
    def __init__(self, bot_token=None, chat_id=None):
        load_dotenv()
        self.bot_token = bot_token or os.getenv("TELEGRAM_BOT_TOKEN")
        self.chat_id = chat_id or os.getenv("TELEGRAM_CHAT_ID")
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
            print(f"Skipping Telegram: {company} - {title}")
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
            requests.post(url, json=payload)
        except Exception as e:
            print(f"Failed to send telegram: {e}")

    def crawl_greenhouse(self, company_id):
        # Greenhouse has a public JSON API: boards.greenhouse.io/v1/boards/<id>/jobs
        print(f"[*] Crawling Greenhouse: {company_id}")
        url = f"https://boards-api.greenhouse.io/v1/boards/{company_id}/jobs"
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            jobs = response.json().get("jobs", [])
            for job in jobs:
                title = job.get("title")
                link = job.get("absolute_url")
                if self.is_match(title):
                    self.process_found_job(company_id.capitalize(), title, link)
        except Exception as e:
            print(f"[!] Error crawling {company_id}: {e}")

    def crawl_lever(self, company_id):
        # Lever has a public JSON API: api.lever.co/v0/postings/<id>
        print(f"[*] Crawling Lever: {company_id}")
        url = f"https://api.lever.co/v0/postings/{company_id}"
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            postings = response.json()
            for post in postings:
                title = post.get("text")
                link = post.get("hostedUrl")
                if self.is_match(title):
                    self.process_found_job(company_id.capitalize(), title, link)
        except Exception as e:
            print(f"[!] Error crawling {company_id}: {e}")

    def crawl_ashby(self, company_id, display_name=None):
        # Ashby is a rising ATS with a clean JSON API
        print(f"[*] Crawling Ashby: {company_id}")
        url = f"https://jobs.ashbyhq.com/api/non-user-facing/job-board/by-handle?handle={company_id}"
        name = display_name or company_id.capitalize()
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            jobs = data.get("jobPostings", [])
            for job in jobs:
                title = job.get("title", "")
                job_id = job.get("id", "")
                link = f"https://jobs.ashbyhq.com/{company_id}/{job_id}"
                if self.is_match(title):
                    self.process_found_job(name, title, link)
        except Exception as e:
            print(f"[!] Error crawling Ashby {company_id}: {e}")

    def is_match(self, title):
        title_lower = title.lower()
        
        # 1. Mandatory Exclusions (Noise Reduction)
        exclusions = ["intern", "junior", "associate", "entry", "internship"]
        if any(x in title_lower for x in exclusions):
            return False

        # 2. Role Matching
        match = False
        for role in self.target_roles:
            if role.lower() in title_lower:
                match = True
                break
        
        if not match: return False

        # 3. Elite Role Detection
        elite_keywords = ["staff", "senior", "principal", "lead", "architect", "head"]
        is_elite = any(x in title_lower for x in elite_keywords)
        
        return True, is_elite

    def process_found_job(self, company, title, link):
        match_result = self.is_match(title)
        if not match_result: return
        
        is_match, is_elite = match_result
        ref_id = self.storage.add_job(company, title, link)
        if ref_id:
            print(f"[+] NEW MATCH: {company} - {title} (ID: {ref_id}, Elite: {is_elite})")
            self.send_telegram(company, title, link, is_elite, ref_id)

    def run_all(self, greenhouse_targets, lever_targets, ashby_targets=None):
        for target in greenhouse_targets:
            self.crawl_greenhouse(target)
            time.sleep(2)

        for target in lever_targets:
            self.crawl_lever(target)
            time.sleep(2)

        if ashby_targets:
            for company_id, display_name in ashby_targets:
                self.crawl_ashby(company_id, display_name)
                time.sleep(2)

if __name__ == "__main__":
    watcher = JobWatcher()
    
    # Initial seed list based on common Tech companies
    greenhouse = ["openai", "figma", "doorDash", "notion", "databricks", "zoox"]
    lever = ["netflix", "nvidia", "superhuman", "zocdoc"]
    
    watcher.run_all(greenhouse, lever)
