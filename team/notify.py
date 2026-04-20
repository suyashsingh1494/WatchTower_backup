import requests
import os
import sys
from dotenv import load_dotenv

load_dotenv("team/.env")

DEV_BOT_TOKEN = os.getenv("DEV_BOT_TOKEN")
DEV_CHAT_ID = os.getenv("DEV_CHAT_ID")
PRIVATE_CHAT_ID = "7505078846"

def send_message(persona, text):
    message = f"<b>[{persona}]</b>: {text}"
    url = f"https://api.telegram.org/bot{DEV_BOT_TOKEN}/sendMessage"
    
    if not DEV_BOT_TOKEN:
        print("Error: No DEV_BOT_TOKEN in .env")
        return
        
    try:
        # Send to Group
        r1 = requests.post(url, data={"chat_id": DEV_CHAT_ID, "text": message, "parse_mode": "HTML"}, timeout=5)
        print(f"Group: {r1.status_code}")
        
        # Send to Private
        r2 = requests.post(url, data={"chat_id": PRIVATE_CHAT_ID, "text": message, "parse_mode": "HTML"}, timeout=5)
        print(f"Private: {r2.status_code}")
    except Exception as e:
        print(f"Failed to send: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python notify.py <persona> <message>")
        sys.exit(1)
    persona = sys.argv[1]
    message = sys.argv[2]
    send_message(persona, message)
