# Experiment 1: Word and Sentence Tokenization

import re

corpus = """Natural Language Processing helps computers understand human language.
Python libraries make text processing easier and faster.
Students learn tokenization, stemming, lemmatization, and classification."""

print(corpus)


######################################################################

sentences = re.split(r'(?<=[.!?])\s+', corpus.strip())

print("Sentence Tokens:")
for i, sentence in enumerate(sentences, start=1):
    print(i, ":", sentence)


######################################################################

words = re.findall(r"\b\w+\b", corpus.lower())

print("Word Tokens:")
print(words)
print("Total words:", len(words))


######################################################################
