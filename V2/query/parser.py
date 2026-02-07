import re
import spacy

nlp = spacy.load("en_core_web_sm")
STOPWORDS = {"looking", "for", "get", "want", "need", "buy", "find", "best"}
PRICE_KEYWORDS = ["under", "less than", "below", "max"]

def parse_query(query: str) -> dict:
    """
    Generic query parser:
    - category: first noun
    - features: adjectives + other nouns
    - brands: proper nouns
    - price_max: numeric value after keywords
    """
    if not query or not isinstance(query, str):
        return {"category": None, "features": [], "price_max": None, "brands": []}

    price_max = None
    query_lower = query.lower()
    price_matches = re.findall(r'(?:' + "|".join(PRICE_KEYWORDS) + r')\s*(\d+)', query_lower)
    if price_matches:
        price_max = int(price_matches[0])

    doc = nlp(query)

    nouns = [token.text for token in doc if token.pos_ in ["NOUN", "PROPN"] and token.text.lower() not in STOPWORDS]
    adjectives = [token.text for token in doc if token.pos_ == "ADJ"]
    proper_nouns = [token.text for token in doc if token.pos_ == "PROPN"]

    category = nouns[0] if nouns else None
    features = adjectives + [n for n in nouns if n != category]
    brands = proper_nouns

    return {
        "category": category,
        "features": features,
        "price_max": price_max,
        "brands": brands
    }
