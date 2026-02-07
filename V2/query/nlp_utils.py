# nlp_utils.py
import spacy
import re

nlp = spacy.load("en_core_web_sm")

def extract_tokens(text: str, keep_pos=["NOUN","PROPN","ADJ"], stopwords=None):
    """
    Generic token extractor:
    - text: string to process
    - keep_pos: list of POS to keep
    - stopwords: set of words to ignore
    Returns: list of unique tokens in order
    """
    if not text or not isinstance(text, str):
        return []

    stopwords = stopwords or set()
    text_clean = re.sub(r"[^\w\s]", "", text)  # remove punctuation
    doc = nlp(text_clean)

    tokens = []
    seen = set()
    for token in doc:
        t = token.text.lower()
        if token.pos_ in keep_pos and t not in stopwords and len(t) > 1 and t not in seen:
            tokens.append(t)
            seen.add(t)
    return tokens
