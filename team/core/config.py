import os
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

# Load env
load_dotenv()

class Config:
    DEV_BOT_TOKEN = os.getenv("DEV_BOT_TOKEN")
    DEV_CHAT_ID = os.getenv("DEV_CHAT_ID")
    UPDATES_BOT_TOKEN = os.getenv("UPDATES_BOT_TOKEN")
    UPDATES_CHAT_ID = os.getenv("UPDATES_CHAT_ID")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3:8b")
    OLLAMA_URL = "http://localhost:11434/api/generate"
