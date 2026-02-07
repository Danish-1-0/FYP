import spacy
import re

nlp = spacy.load("en_core_web_sm")

def extract_features(title: str):

    if not title:
        return []


    title_clean = re.sub(r"[^\w\s]", "", title).lower()
    doc = nlp(title_clean)

    features = []
    for token in doc:
        if token.pos_ in ["NOUN", "PROPN", "ADJ"] and len(token.text) > 1:
            features.append(token.text)


    seen = set()
    features_unique = []
    for f in features:
        if f not in seen:
            seen.add(f)
            features_unique.append(f)

    return features_unique
