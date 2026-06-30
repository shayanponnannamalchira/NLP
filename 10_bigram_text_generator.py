# Experiment 10: Bigram Text Generator

import re
import random
from collections import defaultdict

random.seed(7)

corpus = """nlp is useful for text analysis
nlp is interesting for students
text analysis is useful for search
students learn nlp through examples"""

sentences = corpus.split("\n")
bigram_model = defaultdict(list)

for sentence in sentences:
    tokens = ["<s>"] + re.findall(r"\b\w+\b", sentence.lower()) + ["</s>"]
    for first, second in zip(tokens, tokens[1:]):
        bigram_model[first].append(second)

print("Bigram Model:")
for key, values in bigram_model.items():
    print(key, "->", values)


######################################################################

def generate_text(model, max_words=12):
    current_word = "<s>"
    output = []

    for _ in range(max_words):
        next_word = random.choice(model.get(current_word, ["</s>"]))
        if next_word == "</s>":
            break
        output.append(next_word)
        current_word = next_word

    return " ".join(output)

for i in range(5):
    print("Generated sentence", i + 1, ":", generate_text(bigram_model))


######################################################################
