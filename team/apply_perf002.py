import re

with open('team/watchtower/crawler.py', 'r') as f:
    text = f.read()

# Add self.session = requests.Session() in __init__
if 'self.session = requests.Session()' not in text:
    text = re.sub(r'(def __init__\(self\):\n(?:.*?)self\.chat_id =.*?\n)', r'\g<1>        self.session = requests.Session()\n', text, count=1, flags=re.DOTALL)

# Replace remaining requests.get and requests.post with self.session.get/post
text = text.replace('requests.get', 'self.session.get')
text = text.replace('requests.post', 'self.session.post')

with open('team/watchtower/crawler.py', 'w') as f:
    f.write(text)
