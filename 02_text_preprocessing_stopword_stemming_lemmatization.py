# Experiment 2: Text Preprocessing

import re

texts = [
    "Students are studying natural language processing in classrooms.",
    "Computers processed the documents and removed unnecessary words.",
    "Searching, classified, and ranking are common text mining tasks."
]

stopwords = {"are", "the", "and", "in", "a", "an", "is", "to", "of"}

lemma_map = {
    "are": "be", "studying": "study", "processed": "process", "removed": "remove",
    "searching": "search", "classified": "classify", "ranking": "rank",
    "documents": "document", "tasks": "task", "classrooms": "classroom"
}

def tokenize(text):
    return re.findall(r"\b[a-zA-Z]+\b", text.lower())

def simple_stem(word):
    for suffix in ["ing", "ed", "ly", "es", "s"]:
        if word.endswith(suffix) and len(word) > len(suffix) + 2:
            return word[:-len(suffix)]
    return word

def simple_lemmatize(word):
    return lemma_map.get(word, word)

for text in texts:
    tokens = tokenize(text)
    no_stop = [w for w in tokens if w not in stopwords]
    stems = [simple_stem(w) for w in no_stop]
    lemmas = [simple_lemmatize(w) for w in no_stop]

    print("\nOriginal:", text)
    print("Tokens:", tokens)
    print("After stopword removal:", no_stop)
    print("After stemming:", stems)
    print("After lemmatization:", lemmas)


######################################################################
