# Experiment 5: Manual Bag-of-Words Model

import re

documents = [
    "nlp is fun",
    "nlp is useful",
    "python is useful for nlp"
]

tokenized_docs = [re.findall(r"\b\w+\b", doc.lower()) for doc in documents]
vocabulary = sorted(set(word for doc in tokenized_docs for word in doc))

print("Vocabulary:", vocabulary)


######################################################################

bow_vectors = []

for tokens in tokenized_docs:
    vector = {word: tokens.count(word) for word in vocabulary}
    bow_vectors.append(vector)

for i, vector in enumerate(bow_vectors, start=1):
    print(f"Document {i} BoW vector:")
    print(vector)


######################################################################
