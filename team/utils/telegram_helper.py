import requests
import os
import sys
from dotenv import load_dotenv

def get_updates(token):
    url = f"https://api.telegram.org/bot{token}/getUpdates"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        if not data.get("ok"):
            print(f"Error from Telegram API: {data.get('description')}")
            return
            
        results = data.get("result", [])
        if not results:
            print("No new updates found. Send a message to your bot in the group first.")
            return

        print("\n--- Recent Updates ---")
        for update in results:
            message = update.get("message", {})
            chat = message.get("chat", {})
            chat_id = chat.get("id")
            chat_title = chat.get("title", "Private Chat")
            sender = message.get("from", {}).get("username", "Unknown")
            text = message.get("text", "")
            
            print(f"Group/Chat: {chat_title}")
            print(f"Chat ID: {chat_id}")
            print(f"Sender: @{sender}")
            print(f"Message: {text}")
            print("-" * 20)
            
    except Exception as e:
        print(f"Failed to connect to Telegram: {e}")

if __name__ == "__main__":
    load_dotenv()
    dev_token = os.getenv("DEV_BOT_TOKEN")
    updates_token = os.getenv("UPDATES_BOT_TOKEN")
    
    print("--- Telegram Bot Helper ---")
    print("1. Check Dev Team Bot")
    print("2. Check Job Updates Bot")
    print("3. Enter manual token")
    
    choice = input("Select an option (1-3): ").strip()
    
    if choice == "1":
        if dev_token: get_updates(dev_token)
        else: print("DEV_BOT_TOKEN not found in .env")
    elif choice == "2":
        if updates_token: get_updates(updates_token)
        else: print("UPDATES_BOT_TOKEN not found in .env")
    elif choice == "3":
        token_input = input("Enter Bot Token: ").strip()
        if token_input: get_updates(token_input)
    else:
        print("Invalid choice.")
