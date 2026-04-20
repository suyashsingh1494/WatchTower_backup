import os
import requests
from dotenv import load_dotenv

def register_telegram_commands():
    load_dotenv('/Users/ssaiworkspace/Documents/WatchTower/team/.env')
    
    # 1. Register Dev Bot Commands
    dev_token = os.getenv('DEV_BOT_TOKEN')
    dev_commands = [
        {'command': 'pulse', 'description': '📊 Graphical status report'},
        {'command': 'crawl', 'description': '🕵️ Run job search engine'},
        {'command': 'status', 'description': '📋 View Kanban board'},
        {'command': 'backlog', 'description': '🗄 View Backlog'},
        {'command': 'intel', 'description': '📖 Recruiter intel (e.g. /intel 101)'},
        {'command': 'prep', 'description': '🧠 On-demand practice (dsa/sql)'},
        {'command': 'stats', 'description': '📈 View prep progress'},
        {'command': 'wiki', 'description': '🌐 Get Mobile Wiki link'},
        {'command': 'agents', 'description': '🤖 List team members'},
        {'command': 'help', 'description': '🆘 Show help menu'}
    ]
    _set_cmds(dev_token, dev_commands, "Dev Bot")

    # 2. Register Updates Bot Commands
    updates_token = os.getenv('UPDATES_BOT_TOKEN')
    updates_commands = [
        {'command': 'summary', 'description': '📅 Trigger Daily Job Summary'},
        {'command': 'pulse', 'description': '📊 Graphical status report'},
        {'command': 'help', 'description': '🆘 Show help menu'}
    ]
    _set_cmds(updates_token, updates_commands, "Updates Bot")

def _set_cmds(token, commands, name):
    if not token:
        print(f"Error: {name} token not found.")
        return
    url = f'https://api.telegram.org/bot{token}/setMyCommands'
    try:
        resp = requests.post(url, json={'commands': commands})
        if resp.status_code == 200:
            print(f"✅ Commands registered successfully for {name}!")
        else:
            print(f"❌ Failed to register commands for {name}: {resp.status_code} {resp.text}")
    except Exception as e:
        print(f"❌ Connection error for {name}: {e}")

if __name__ == "__main__":
    register_telegram_commands()
