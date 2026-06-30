# Experiment 13: Naive Bayes Text Classification

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

texts = [
    "win money now claim your prize",
    "limited offer win cash today",
    "meeting schedule for project discussion",
    "please review the project report",
    "cheap prize offer just for you",
    "team meeting moved to tomorrow"
]

labels = ["spam", "spam", "ham", "ham", "spam", "ham"]

model = Pipeline([
    ("vectorizer", CountVectorizer()),
    ("classifier", MultinomialNB())
])

model.fit(texts, labels)
print("Model training completed.")


######################################################################

test_messages = [
    "win cash prize today",
    "project meeting schedule",
    "please review the report"
]

predictions = model.predict(test_messages)

for message, prediction in zip(test_messages, predictions):
    print(message, "->", prediction)


######################################################################
