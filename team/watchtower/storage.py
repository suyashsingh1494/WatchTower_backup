import sqlite3
import hashlib
import os

class JobStorage:
    def __init__(self, db_path=None):
        if db_path is None:
            # Create a path relative to this script
            base_dir = os.path.dirname(os.path.abspath(__file__))
            self.db_path = os.path.join(base_dir, "jobs.db")
        else:
            self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS jobs (
                    ref_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    job_hash TEXT UNIQUE,
                    company TEXT,
                    title TEXT,
                    link TEXT,
                    notified_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def _generate_hash(self, company, link):
        return hashlib.sha256(f"{company}:{link}".encode()).hexdigest()

    def is_new(self, company, link):
        job_hash = self._generate_hash(company, link)
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT 1 FROM jobs WHERE job_hash = ?", (job_hash,))
            return cursor.fetchone() is None

    def add_job(self, company, title, link):
        job_hash = self._generate_hash(company, link)
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.execute(
                    "INSERT INTO jobs (job_hash, company, title, link) VALUES (?, ?, ?, ?)",
                    (job_hash, company, title, link)
                )
                return cursor.lastrowid
        except sqlite3.IntegrityError:
            return None

    def get_job_by_ref_id(self, ref_id):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT company, title, link FROM jobs WHERE ref_id = ?", (ref_id,))
            return cursor.fetchone()

if __name__ == "__main__":
    # Test
    storage = JobStorage("test_jobs.db")
    print(f"Is new? {storage.is_new('TestCo', 'http://test.com/1')}")
    storage.add_job("TestCo", "Developer", "http://test.com/1")
    print(f"Is new? {storage.is_new('TestCo', 'http://test.com/1')}")
    os.remove("test_jobs.db")
