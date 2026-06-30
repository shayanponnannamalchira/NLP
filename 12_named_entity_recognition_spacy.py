# Experiment 12: Named Entity Recognition Using spaCy

import spacy

text = "Google was founded in California. Sundar Pichai is the CEO of Google. Microsoft is located in Redmond."

try:
    nlp = spacy.load("en_core_web_sm")
    print("Loaded model: en_core_web_sm")
except Exception:
    nlp = spacy.blank("en")
    ruler = nlp.add_pipe("entity_ruler")
    patterns = [
        {"label": "ORG", "pattern": "Google"},
        {"label": "ORG", "pattern": "Microsoft"},
        {"label": "PERSON", "pattern": "Sundar Pichai"},
        {"label": "GPE", "pattern": "California"},
        {"label": "GPE", "pattern": "Redmond"},
    ]
    ruler.add_patterns(patterns)
    print("Using blank spaCy model with EntityRuler fallback.")

doc = nlp(text)

print("\nText:")
print(text)

print("\nExtracted Entities:")
for ent in doc.ents:
    print(ent.text, "->", ent.label_)


######################################################################
