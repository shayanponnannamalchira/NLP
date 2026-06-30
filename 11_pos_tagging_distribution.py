# Experiment 11: POS Tagging and Distribution

import re
from collections import Counter

text = "Students learn natural language processing. Python programs analyze text documents quickly."

def simple_pos_tag(word):
    w = word.lower()
    if w in {"a", "an", "the"}:
        return "DET"
    if w.endswith("ly"):
        return "ADV"
    if w in {"learn", "analyze", "process", "study"} or w.endswith("ing") or w.endswith("ed"):
        return "VERB"
    if w in {"natural", "simple", "useful"}:
        return "ADJ"
    return "NOUN"

tokens = re.findall(r"\b[a-zA-Z]+\b", text)
tagged_words = [(word, simple_pos_tag(word)) for word in tokens]

print("POS Tagged Words:")
for word, tag in tagged_words:
    print(word, "->", tag)


######################################################################

tag_distribution = Counter(tag for word, tag in tagged_words)

print("Tag Distribution:")
for tag, count in tag_distribution.items():
    print(tag, ":", count)


######################################################################
