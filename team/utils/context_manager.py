import json
import os
import threading

class ContextManager:
    def __init__(self, history_file="team/logs/chat_history.json", max_history=15):
        self.history_file = history_file
        self.max_history = max_history
        self.lock = threading.Lock()
        self._init_history()

    def _init_history(self):
        if not os.path.exists(self.history_file):
            os.makedirs(os.path.dirname(self.history_file), exist_ok=True)
            with open(self.history_file, "w") as f:
                json.dump([], f)

    def add_message(self, sender, text):
        with self.lock:
            history = self.get_history_locked()
            history.append({"sender": sender, "text": text})
            
            # Keep only the last N messages
            if len(history) > self.max_history:
                history = history[-self.max_history:]
                
            with open(self.history_file, "w") as f:
                json.dump(history, f, indent=2)

    def get_history(self):
        with self.lock:
            return self.get_history_locked()

    def get_history_locked(self):
        try:
            with open(self.history_file, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def get_formatted_history(self):
        history = self.get_history()
        if not history:
            return "No previous conversation."
            
        formatted = []
        for msg in history:
            formatted.append(f"{msg['sender']}: {msg['text']}")
        return "\n".join(formatted)

if __name__ == "__main__":
    # Test
    cm = ContextManager("test_history.json")
    cm.add_message("User", "Hello team")
    cm.add_message("Adam", "Hi there!")
    print(cm.get_formatted_history())
    os.remove("test_history.json")
