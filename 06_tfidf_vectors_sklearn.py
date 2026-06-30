# Experiment 6: TF-IDF Vectorization

from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

documents = [
    "machine learning improves natural language processing",
    "deep learning is useful for text classification",
    "tf idf is used in document search engines",
    "python supports natural language processing tasks"
]

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(documents)

feature_names = vectorizer.get_feature_names_out()
df = pd.DataFrame(tfidf_matrix.toarray(), columns=feature_names)

print("TF-IDF Matrix:")
display(df.round(3))


######################################################################
