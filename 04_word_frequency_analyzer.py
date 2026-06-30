# Experiment 4: Word Frequency Analyzer

import re
from collections import Counter

documents = [
    "NLP is useful for text mining and text analytics.",
    "Text mining includes classification and clustering.",
    "Analytics and NLP help in document understanding."
]

all_words = []
for doc in documents:
    words = re.findall(r"\b[a-zA-Z]+\b", doc.lower())
    all_words.extend(words)

frequency = Counter(all_words)

print("Word Frequency:")
for word, count in frequency.most_common():
    print(word, ":", count)

print("\nTop 5 frequent words:")
print(frequency.most_common(5))


######################################################################
