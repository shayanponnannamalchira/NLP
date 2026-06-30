# Experiment 9: Bigram Language Model

import re
from collections import Counter

corpus = "nlp is useful nlp is interesting nlp helps text processing"
tokens = ["<s>"] + re.findall(r"\b\w+\b", corpus.lower()) + ["</s>"]
unigram_counts = Counter(tokens)
bigram_counts = Counter(zip(tokens, tokens[1:]))

print("Tokens:", tokens)
print("\nBigram Counts:")
for bigram, count in bigram_counts.items():
    print(bigram, ":", count)


######################################################################

bigram_probabilities = {}
for (w1, w2), count in bigram_counts.items():
    bigram_probabilities[(w1, w2)] = count / unigram_counts[w1]

print("Bigram Probabilities:")
for bigram, probability in bigram_probabilities.items():
    print(bigram, ":", round(probability, 3))


######################################################################

sentence = "<s> nlp is useful </s>".split()
probability = 1
for i in range(len(sentence) - 1):
    probability *= bigram_probabilities.get((sentence[i], sentence[i + 1]), 0)

print("Sentence:", " ".join(sentence))
print("Bigram sentence probability:", round(probability, 6))


######################################################################
