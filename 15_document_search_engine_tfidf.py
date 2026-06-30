# Experiment 15: Document Search Engine Using TF-IDF

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

documents = [
    "Natural language processing is used for text analysis.",
    "Machine learning helps in classification and prediction.",
    "Search engines rank documents using similarity methods.",
    "Python is useful for data science and NLP applications.",
    "TF-IDF represents the importance of words in documents."
]

query = "nlp text search"

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(documents)
query_vector = vectorizer.transform([query])
scores = cosine_similarity(query_vector, tfidf_matrix).flatten()

results = pd.DataFrame({
    "Document": documents,
    "Similarity Score": scores
}).sort_values(by="Similarity Score", ascending=False)

print("Search Query:", query)
display(results.round(3))


######################################################################

print("Ranked Search Results:")
for rank, row in enumerate(results.itertuples(index=False), start=1):
    print(rank, "| Score:", round(row[1], 3), "|", row[0])


######################################################################
