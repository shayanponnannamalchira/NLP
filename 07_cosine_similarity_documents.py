# Experiment 7: Cosine Similarity Between Documents

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

documents = [
    "nlp uses text preprocessing and tokenization",
    "text preprocessing is important in natural language processing",
    "cricket is a popular outdoor sport",
    "document similarity uses vector space models"
]

vectorizer = TfidfVectorizer()
tfidf = vectorizer.fit_transform(documents)
similarity_matrix = cosine_similarity(tfidf)

df = pd.DataFrame(similarity_matrix, index=[f"Doc{i}" for i in range(1, 5)], columns=[f"Doc{i}" for i in range(1, 5)])
display(df.round(3))


######################################################################

max_score = -1
pair = None
for i in range(len(documents)):
    for j in range(i + 1, len(documents)):
        score = similarity_matrix[i][j]
        if score > max_score:
            max_score = score
            pair = (i + 1, j + 1)

print("Most similar pair:", pair)
print("Similarity score:", round(max_score, 3))


######################################################################
