STOPWORDS = {
    "looking", "for", "get", "want", "need",
    "buy", "find", "best"
}

def extract_intent(parsed: dict) -> dict:
    tokens = parsed.get("tokens", [])
    price_max = parsed.get("price_max")

    category = None
    features = []
    brands = []

    for t in tokens:
        word = t["lower"]

        
        if category is None and t["pos"] in ["NOUN", "PROPN"]:
            if word not in STOPWORDS:
                category = word
                continue

        
        if t["pos"] == "PROPN":
            brands.append(t["text"])

        
        if t["pos"] in ["ADJ", "NOUN"]:
            if word not in STOPWORDS and word != category:
                features.append(word)

        
        if t["pos"] == "VERB" and t["tag"].endswith("ing"):
            features.append(word)

    return {
        "category": category,
        "features": list(set(features)),
        "brands": list(set(brands)),
        "price_max": price_max
    }
