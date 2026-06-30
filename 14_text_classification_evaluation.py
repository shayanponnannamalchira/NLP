# Experiment 14: Classification Evaluation

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix, classification_report
from sklearn.model_selection import train_test_split
import pandas as pd

texts = [
    "win money now claim your prize",
    "limited offer win cash today",
    "cheap prize offer just for you",
    "free money prize available",
    "meeting schedule for project discussion",
    "please review the project report",
    "team meeting moved to tomorrow",
    "submit the assignment report today"
]

labels = ["spam", "spam", "spam", "spam", "ham", "ham", "ham", "ham"]

X_train, X_test, y_train, y_test = train_test_split(texts, labels, test_size=0.25, random_state=42, stratify=labels)

model = Pipeline([
    ("vectorizer", CountVectorizer()),
    ("classifier", MultinomialNB())
])

model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print("Test Texts:", X_test)
print("Actual Labels:", y_test)
print("Predicted Labels:", list(y_pred))


######################################################################

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, pos_label="spam")
recall = recall_score(y_test, y_pred, pos_label="spam")
cm = confusion_matrix(y_test, y_pred, labels=["spam", "ham"])

print("Accuracy:", round(accuracy, 3))
print("Precision:", round(precision, 3))
print("Recall:", round(recall, 3))

print("\nConfusion Matrix:")
display(pd.DataFrame(cm, index=["Actual spam", "Actual ham"], columns=["Predicted spam", "Predicted ham"]))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))


######################################################################
