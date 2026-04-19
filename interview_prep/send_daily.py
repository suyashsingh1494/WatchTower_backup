import os
import sys

# Add the parent directory to the path so we can import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from prep_engine import PrepEngine

if __name__ == "__main__":
    print("Initializing PrepEngine for Daily Broadcast...")
    engine = PrepEngine()
    
    print(f"Using Bot Token: {engine.bot_token[:10]}...")
    print(f"Target Chat ID: {engine.chat_id}")
    
    print("Dispatching Daily Drill...")
    engine.send_daily_drill()
    print("Daily Drill sent successfully!")
