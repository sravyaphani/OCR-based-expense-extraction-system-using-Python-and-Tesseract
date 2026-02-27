import re

def clean_text(raw_text):
    text = raw_text.lower()

    text = re.sub(r'[^a-z0-9./\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()

    return text
