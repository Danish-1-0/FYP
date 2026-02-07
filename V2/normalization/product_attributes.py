import re

ATTRIBUTE_BLACKLIST = {
    "with", "and", "for", "the", "new", "latest", "original"
}

def extract_attributes(title: str) -> list:
    if not title:
        return []

    text = title.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    tokens = text.split()

    attributes = []
    for t in tokens:
        if len(t) > 2 and t not in ATTRIBUTE_BLACKLIST:
            attributes.append(t)

    return list(dict.fromkeys(attributes)) 
