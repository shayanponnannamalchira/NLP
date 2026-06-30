# Experiment 3: Text Cleaning Using Regular Expressions

import re

raw_text = """Visit https://example.com for NLP tutorials!!!
Call 9876543210 or email test@example.com. Price: 500. #AI #NLP"""

print("Raw Text:")
print(raw_text)


######################################################################

cleaned = re.sub(r"http\S+|www\.\S+", "", raw_text)
cleaned = re.sub(r"\S+@\S+", "", cleaned)
cleaned = re.sub(r"\d+", "", cleaned)
cleaned = re.sub(r"[^a-zA-Z\s]", "", cleaned)
cleaned = re.sub(r"\s+", " ", cleaned).strip().lower()

print("Cleaned Text:")
print(cleaned)


######################################################################
