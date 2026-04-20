import sys
import os
import time

# Add the parent directory to the path to import JobWatcher properly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from watchtower.crawler import JobWatcher

def run_e2e_test():
    print("🚀 Starting End-to-End Test for 3 Job Postings...")
    watcher = JobWatcher()
    
    test_jobs = [
        {
            "company": "Google",
            "title": "Senior Data Engineer",
            "link": "https://www.google.com/about/careers/applications/jobs/results/12345",
            "is_elite": True
        },
        {
            "company": "Amazon",
            "title": "Analytics Engineer",
            "link": "https://amazon.jobs/en/jobs/23456",
            "is_elite": False
        },
        {
            "company": "Meta",
            "title": "Staff Data Platform Engineer",
            "link": "https://www.metacareers.com/jobs/34567",
            "is_elite": True
        }
    ]
    
    for i, job in enumerate(test_jobs, 1):
        print(f"[{i}/3] Dispatching mock job for {job['company']}...")
        # We use process_found_job to ensure it goes through the same logic as real discovery
        # (storage check + telegram)
        watcher.process_found_job(job['company'], job['title'], job['link'])
        time.sleep(1) # Small delay for realism
        
    print("\n✅ End-to-End Test Complete!")
    print("Check your Telegram group for 3 NEW JOB POSTED alerts.")

if __name__ == "__main__":
    run_e2e_test()
