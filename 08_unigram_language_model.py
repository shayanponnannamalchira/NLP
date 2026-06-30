# Experiment 8: Unigram Language Model

import re
from collections import Counter

corpus = "nlp is useful nlp is interesting nlp helps text processing"
tokens = re.findall(r"\b\w+\b", corpus.lower())
word_counts = Counter(tokens)
total_words = len(tokens)

print("Tokens:", tokens)
print("Word Counts:", word_counts)
print("Total words:", total_words)


######################################################################

unigram_probabilities = {word: count / total_words for word, count in word_counts.items()}

print("Unigram Probabilities:")
for word, probability in unigram_probabilities.items():
    print(word, ":", round(probability, 3))


######################################################################

sentence = "nlp is useful"
probability = 1
for word in sentence.split():
    probability *= unigram_probabilities.get(word, 0)

print("Sentence:", sentence)
print("Unigram sentence probability:", round(probability, 6))


######################################################################
