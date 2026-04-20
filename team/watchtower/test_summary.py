import os
import sys
from dotenv import load_dotenv

# Add parent dir to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from watchtower.crawler import JobWatcher
from watchtower.storage import JobStorage

def test_summary_logic():
    print("🚀 Testing Daily Summary Logic...")
    
    # 1. Setup mock jobs in DB
    storage = JobStorage()
    # Add some jobs that haven't been notified yet
    storage.add_job("TestCo_1", "Senior Data Engineer", "https://test.com/1")
    storage.add_job("TestCo_2", "Staff Analytics Engineer", "https://test.com/2")
    storage.add_job("TestCo_3", "Junior Dev", "https://test.com/3")
    
    print("[*] Mock jobs added to database.")
    
    # 2. Trigger summary
    load_dotenv("team/.env")
    watcher = JobWatcher()
    watcher.send_daily_summary()
    
    print("\n✅ Summary test command sent. Check your Telegram Group!")

if __name__ == "__main__":
    test_summary_logic()
