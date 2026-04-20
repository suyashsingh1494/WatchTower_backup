import requests
import os
from dotenv import load_dotenv

load_dotenv("team/.env")

DEV_BOT_TOKEN = os.getenv("DEV_BOT_TOKEN")
DEV_CHAT_ID = os.getenv("DEV_CHAT_ID")
PRIVATE_CHAT_ID = "7505078846"

message = """<b>[PM] Adam Posner</b>: Listen up, peasants! The Manager has spoken, and frankly, I'm thrilled. We finally have names!

Meet the 'WatchTower Warriors':

🧠 <b>Sundar Piccho [Intelligence]</b>: Our resident genius. He quotes poetry and builds neural networks. He's hyper-active, so don't blink or you'll miss a data layer.

🎨 <b>Erick Sabastian [Visualizer]</b>: Dry wit, British accent, artistic obsession. He thinks data is marble and he's Michelangelo. 

⚡️ <b>Marc-Z [Interface]</b>: He lives in the metaverse and believes CSS can cure diseases. If it isn't 120fps, he doesn't want it.

🧥 <b>Jensen H. [Enforcer]</b>: The leather jacket guy. If he finds a bug, he treats it as a declaration of war. 

And of course, me. Your Strategic Dictator. Now that we're properly introduced, back to work! Efficiency is a religion, people! Wawaweewa!"""

url = f"https://api.telegram.org/bot{DEV_BOT_TOKEN}/sendMessage"

if DEV_BOT_TOKEN:
    res1 = requests.post(url, data={"chat_id": DEV_CHAT_ID, "text": message, "parse_mode": "HTML"})
    print(f"Group send: {res1.status_code} - {res1.text}")
    res2 = requests.post(url, data={"chat_id": PRIVATE_CHAT_ID, "text": message, "parse_mode": "HTML"})
    print(f"Private send: {res2.status_code} - {res2.text}")
else:
    print("Bot token not found in env.")
