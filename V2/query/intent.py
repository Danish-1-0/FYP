import re
import spacy

nlp = spacy.load("en_core_web_sm")
PRICE_KEYWORDS = ["under", "less than", "below", "max"]

def extract_intent(query: str) -> dict:

    if not query or not isinstance(query, str):
        return {"features": [], "category": None, "price_max": None}

    price_max = None
    query_lower = query.lower()


    price_matches = re.findall(r'(?:' + "|".join(PRICE_KEYWORDS) + r')\s*(\d+)', query_lower)
    if price_matches:
        price_max = int(price_matches[0])

    doc = nlp(query)
    category = None
    features = []

    for token in doc:
        text = token.text.lower()

        
        if category is None and token.pos_ in ["NOUN", "PROPN"]:
            category = text

        
        if token.pos_ in ["ADJ", "NOUN", "PROPN"]:
            if text != category and text not in features:
                features.append(text)
        elif token.pos_ == "VERB" and token.tag_.endswith("ing"):
            if text not in features:
                features.append(text)

    return {
        "features": features,
        "category": category,
        "price_max": price_max
    }
