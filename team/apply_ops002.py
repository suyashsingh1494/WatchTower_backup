import re

with open('team/fleet_orchestrator.py', 'r') as f:
    text = f.read()

# 1. Add import signal
if 'import signal' not in text:
    text = text.replace('import time', 'import time\nimport signal\nimport sys')

# 2. Add flag to AgentFleet
text = re.sub(r'(class AgentFleet:\n\s+def __init__\(self\):\n)', r'\g<1>        self.running = True\n', text)

# 3. Add shutdown handler to AgentFleet
shutdown_method = '''
    def shutdown(self, signum, frame):
        logger.info(f"\\n[!] Received signal {signum}. Commencing graceful shutdown...")
        self.running = False
        sys.exit(0)
'''
if 'def shutdown(self' not in text:
    text = re.sub(r'(class AgentFleet:\n.*?\n\s+def __init__\(self\):)', r'class AgentFleet:\n' + shutdown_method + r'\n    def __init__(self):', text, count=1, flags=re.DOTALL)

# 4. Modify while True -> while self.running:
text = text.replace('while True:', 'while self.running:')

# 5. Register signals
hook = '''
        signal.signal(signal.SIGINT, self.shutdown)
        signal.signal(signal.SIGTERM, self.shutdown)
'''
if 'signal.signal(signal.SIGINT' not in text:
    text = re.sub(r'(def listen_loop\(self\):\n\s+import threading\n)', r'\g<1>' + hook, text)

with open('team/fleet_orchestrator.py', 'w') as f:
    f.write(text)
