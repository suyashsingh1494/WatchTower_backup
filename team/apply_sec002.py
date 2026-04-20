with open('team/fleet_orchestrator.py', 'r') as f:
    text = f.read()

sanitization_logic = '''
    def sanitize_input(self, text):
        # SEC-002: Basic sanitization to prevent Telegram injection/XSS into SQLite/Ollama
        if not text:
            return ""
        # Remove null bytes
        text = text.replace('\\x00', '')
        # Simple dangerous pattern stripping
        import re
        dangerous_patterns = [r'(?i)PRAGMA', r'(?i)DROP TABLE', r'(?i)DELETE FROM', r'\\$\\(']
        for pattern in dangerous_patterns:
            text = re.sub(pattern, '', text)
        return text.strip()

    def handle_message(self, update, token, chat_id, bot_name):'''

text = text.replace('    def handle_message(self, update, token, chat_id, bot_name):', sanitization_logic, 1)

old_ext = '        cmd_text = update["message"].get("text", "")'
new_ext = '        cmd_text = self.sanitize_input(update["message"].get("text", ""))'
text = text.replace(old_ext, new_ext, 1)

with open('team/fleet_orchestrator.py', 'w') as f:
    f.write(text)
