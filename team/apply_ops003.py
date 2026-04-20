import re

with open('team/fleet_orchestrator.py', 'r') as f:
    text = f.read()

# 1. Add threading import to top if not present
if 'import threading' not in text[:500]: # top region
    text = text.replace('import json', 'import json\nimport threading', 1)

# 2. Add semaphore initialization to AgentFleet.__init__
if 'self.ollama_semaphore' not in text:
    init_mod = r'        self.running = True\n        # Semaphore to prevent local Ollama GPU from crashing under heavy load\n        self.ollama_semaphore = threading.BoundedSemaphore(1)\n'
    text = re.sub(r'        self.running = True\n', init_mod, text)

# 3. Add semaphore lock around ask_ollama requests.post
if 'with self.ollama_semaphore:' not in text:
    old_post = r'        response = requests\.post\("http://localhost:11434/api/generate", json=payload\)'
    new_post = '''        with self.ollama_semaphore:
            response = requests.post("http://localhost:11434/api/generate", json=payload)'''
    text = re.sub(old_post, new_post, text)

# 4. Same for specific embeddings calls if they exist, but ask_ollama is the main one.

with open('team/fleet_orchestrator.py', 'w') as f:
    f.write(text)
