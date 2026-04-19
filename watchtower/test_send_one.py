import sys
import os

# Add the parent directory to the path to import JobWatcher properly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from watchtower.crawler import JobWatcher

if __name__ == "__main__":
    print("Initializing JobWatcher for single job test broadcast...")
    watcher = JobWatcher()
    
    print(f"Using Bot Token: {watcher.bot_token[:10]}...")
    print(f"Target Chat ID: {watcher.chat_id}")
    
    # Send one mock (or real) elite job alert to verify formatting
    print("Dispatching test job alert...")
    
    company = "Figma"
    title = "Data Platform Engineer"
    link = "https://boards.greenhouse.io/figma/jobs/5840332004"
    is_elite = True  # We can test the 💎 Elite role tag!
    ref_id = 999
    
    watcher.send_telegram(company, title, link, is_elite, ref_id)
    
    print("Job Alert sent successfully!")
