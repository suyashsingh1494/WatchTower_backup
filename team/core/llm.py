import requests
import threading

class LLMEngine:
    def __init__(self, ollama_url="http://localhost:11434/api/generate", model="llama3:8b"):
        self.ollama_url = ollama_url
        self.model = model
        self.semaphore = threading.BoundedSemaphore(1)

    def ask(self, system_prompt, user_prompt, context_manager):
        # Include chat history for context
        history = context_manager.get_formatted_history()
        full_prompt = f"System: {system_prompt}\\n\\nRecent Conversation History:\\n{history}\\n\\nUser: {user_prompt}"
        
        payload = {
            "model": self.model,
            "prompt": full_prompt,
            "stream": False
        }
        try:
            with self.semaphore:
                response = requests.post(self.ollama_url, json=payload)
            return response.json().get("response", "Error: No response from Ollama")
        except Exception as e:
            return f"Error: {e}"
