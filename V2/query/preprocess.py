import re

def preprocess(query: str) -> str:

    if not isinstance(query, str):
        raise ValueError("Query must be a string")

    # Replace non-alphanumeric characters with a space
    query = re.sub(r"[^a-zA-Z0-9\s]", " ", query)
    # Collapse multiple spaces
    query = re.sub(r"\s+", " ", query)
    # Lowercase
    return query.strip().lower()
