import re
import spacy

nlp = spacy.load("en_core_web_sm")

PRICE_KEYWORDS = ["under", "less than", "below", "max"]

def parse_query(query: str) -> dict:
    if not query or not isinstance(query, str):
        return {
            "tokens": [],
            "price_max": None
        }

    
    price_max = None
    query_lower = query.lower()

    matches = re.findall(
        r'(?:' + "|".join(PRICE_KEYWORDS) + r')\s*(\d+)',
        query_lower
    )
    if matches:
        price_max = int(matches[0])

    doc = nlp(query)

    tokens = []
    for token in doc:
        tokens.append({
            "text": token.text,
            "lower": token.text.lower(),
            "pos": token.pos_,
            "tag": token.tag_
        })

    return {
        "tokens": tokens,
        "price_max": price_max
    }
