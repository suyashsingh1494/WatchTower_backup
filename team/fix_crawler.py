import re

with open('team/watchtower/crawler.py', 'r') as f:
    text = f.read()

# Replace print with logger
if "import logging" not in text:
    text = 'import logging\nlogger = logging.getLogger(__name__)\n\n' + text

text = re.sub(r'print\(f\"\[!\] (.*?)\"\)', r'logger.error(f"\1")', text)
text = re.sub(r'print\(f\"\[\+\] (.*?)\"\)', r'logger.info(f"\1")', text)
text = re.sub(r'print\(f\"\[\*\] (.*?)\"\)', r'logger.info(f"\1")', text)
text = re.sub(r'print\(\"\[✓\] (.*?)\"\)', r'logger.info("\1")', text)
text = re.sub(r'print\(\"\[!\] (.*?)\"\)', r'logger.warning("\1")', text)
text = re.sub(r'print\(f\"(.*?)\"\)', r'logger.error(f"\1")', text)

with open('team/watchtower/crawler.py', 'w') as f:
    f.write(text)
