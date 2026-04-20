import re
with open('team/fleet_orchestrator.py', 'r') as f:
    text = f.read()

text = text.replace('from core.companies import get_target_companies', 'from core.companies import get_target_companies\nfrom core.llm import LLMEngine')

text = re.sub(
    r'self\.ollama_semaphore = threading\.BoundedSemaphore\(1\).*?self\.ollama_url = "http://localhost:11434/api/generate"\s+',
    r'self.llm = LLMEngine(model=self.model)\n        ',
    text,
    flags=re.DOTALL
)

# Extract and delete the ask_ollama function dynamically via regex to avoid string quoting hell
text = re.sub(
    r'    def ask_ollama.*?return f"Error: \{e\}"\n',
    r'',
    text,
    flags=re.DOTALL
)

text = text.replace('self.ask_ollama(', 'self.llm.ask(')
text = text.replace('system_prompt, user_prompt', 'system_prompt, user_prompt, self.context')

with open('team/fleet_orchestrator.py', 'w') as f:
    f.write(text)
